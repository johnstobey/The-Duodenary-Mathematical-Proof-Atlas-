#!/usr/bin/env python3
"""DUO-CRYPT-01: authenticated 12×12 coordinate carrier, not a novel cipher.
Decrypt: python duo_crypt.py decrypt --base-url <raw directory URL> --out packet.zip
Key: SNOWFLAKE_KEY_HEX environment variable, or interactive secure prompt.
Requires cryptography. No key or plaintext is stored in the public bundle.
"""
import argparse, getpass, hashlib, json, os, secrets, sys, urllib.request
from pathlib import Path
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

FORMAT='DUO-CRYPT-01/v1'; N=12; CELLS=N*N
GEOMETRY='CRT(4,3)/square-first/observer-shift/reciprocal-product-v1'
def require(b, why):
    if not b: raise ValueError(why)
def canonical(o): return json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def sha(b): return hashlib.sha256(b).hexdigest()
def crt(e,m): return (9*e+4*m)%12
R=tuple(crt(e,m) for m in range(3) for e in range(4))
def path():
    # Winding index uses CRT; each next winding translates the inner frame.
    # It is a product carrier, not the cyclic group Z/144Z.
    return [(r,(k+r)%12) for r in R for k in R]
def inverse(r,c): return 12*R.index(r)+R.index((c-r)%12)
def bound(n,i): return (i*n//CELLS,(i+1)*n//CELLS)
def name(r): return f'sector-{r:02d}.enc'
def frame(key,h,r,c):
    info=canonical([FORMAT,GEOMETRY,h['packet_id'],r,c,r%4,r%3,c%4,c%3])
    return HKDF(algorithm=hashes.SHA256(),length=32,salt=bytes.fromhex(h['packet_id']),info=info).derive(key)
def aad(h,i,r,c): return canonical([h,i,r,c,list(bound(h['size'],i))])
def validate_key(key): require(isinstance(key,bytes) and len(key)==32,'expected 256-bit key')
def header_validate(h):
    require(set(h)=={'format','geometry','packet_id','size','cells'},'unexpected header fields')
    require(h['format']==FORMAT and h['geometry']==GEOMETRY and h['cells']==CELLS,'unsupported profile')
    require(type(h['size']) is int and h['size']>=0 and len(bytes.fromhex(h['packet_id']))==32,'invalid archive metadata')

def seal(data,key,random=secrets.token_bytes):
    validate_key(key); h={'format':FORMAT,'geometry':GEOMETRY,'packet_id':random(32).hex(),'size':len(data),'cells':CELLS}
    blobs={name(r):bytearray() for r in range(N)}
    for i,(r,c) in enumerate(path()):
        a,b=bound(len(data),i);nonce=random(12)
        blobs[name(r)]+=nonce+AESGCM(frame(key,h,r,c)).encrypt(nonce,data[a:b],aad(h,i,r,c))
    blobs={k:bytes(v) for k,v in blobs.items()}
    return {'header':h,'sectors':{k:{'sha256':sha(v),'length':len(v)} for k,v in blobs.items()}},blobs

def open_packet(manifest,blobs,key):
    validate_key(key);require(set(manifest)=={'header','sectors'},'unexpected manifest fields');h=manifest['header'];header_validate(h)
    expected={name(r) for r in range(N)}
    require(set(manifest['sectors'])==set(blobs)==expected,'missing or extra sectors')
    for n,b in blobs.items():
        require(manifest['sectors'][n]=={'sha256':sha(b),'length':len(b)},'ciphertext digest mismatch: '+n)
    offset={n:0 for n in blobs};parts=[None]*CELLS
    for i,(r,c) in enumerate(path()):
        n=name(r);a,b=bound(h['size'],i);p=offset[n];q=p+12+(b-a)+16;record=blobs[n][p:q]
        require(len(record)==q-p,'truncated record');offset[n]=q
        parts[inverse(r,c)]=AESGCM(frame(key,h,r,c)).decrypt(record[:12],record[12:],aad(h,i,r,c))
    require(all(offset[n]==len(blobs[n]) for n in expected),'trailing ciphertext')
    data=b''.join(parts);require(len(data)==h['size'],'size mismatch');return data

def geometry_verify(native_dir):
    """Verify the carrier against the actual provided pinned research kernel."""
    p=Path(native_dir).resolve();pins=json.loads((p/'manifest.json').read_text());counts={}
    def ck(k,b):
        require(b,k);counts[k]=counts.get(k,0)+1
    for x in pins:
        b=(p/x['name']).read_bytes();ck('source_git_blob',hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==x['sha'])
    sys.path.insert(0,str(p));import kernel as K, verify as G, kernel4 as F
    ck('registry_exact',list(K.registry())==json.loads((p/'ALGORITHMS_48.json').read_text()))
    for k in range(12):
        ck('square_triangle_crt',F.crt(k%4,k%3)==k)
        tri=K.native_occurrence(24,0,k,0,'BIND-V1');sq=K.native_occurrence(36,0,k,0,'BIND-V1')
        ck('unique_incidence',G.pitches(G.pm(tri['ordered_support'])&G.pm(sq['ordered_support']))==(k,))
    pts=path();ck('full_product_bijection',len(pts)==len(set(pts))==144)
    for i,(r,c) in enumerate(pts):
        ck('inverse_address',inverse(r,c)==i)
        raw=R[i%12];f=K.compose_kernel(K.native('H%02d'%(13+r)),raw)
        inv=K.compose_kernel(K.native('H%02d'%(13+(-r)%12)),c)
        ck('native_typed_forward',K.verify_composition(f) and G.pitches(K.recover_chord(f.output))==(c,))
        ck('native_typed_inverse',K.verify_composition(inv) and G.pitches(K.recover_chord(inv.output))==(raw,))
    cycle=pts+[pts[0]]
    for j in range(2):
        acc=F.certify(F.I)
        for a,b in zip(cycle,cycle[1:]):
            d=(b[j]-a[j])%12;g=F.certify(tuple((k+d)%12 for k in range(12)));acc=F.combine(g,acc,'L')
        ck('closed_product_axis',acc.permutation==F.I)
        acc=F.certify(F.I)
        for a,b in zip(reversed(cycle),list(reversed(cycle))[1:]):
            d=(b[j]-a[j])%12;g=F.certify(tuple((k+d)%12 for k in range(12)));acc=F.combine(g,acc,'L')
        ck('reciprocal_axis_return',acc.permutation==F.I)
    return counts

def fetch(base,n):
    if base.startswith('https://'):
        with urllib.request.urlopen(base.rstrip('/')+'/'+n,timeout=120) as r:return r.read()
    return (Path(base)/n).read_bytes()
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='mode',required=True)
    d=sub.add_parser('decrypt');d.add_argument('--base-url',required=True);d.add_argument('--out',type=Path,required=True)
    v=sub.add_parser('verify-geometry');v.add_argument('--native-dir',required=True)
    a=p.parse_args()
    if a.mode=='verify-geometry':print(json.dumps(geometry_verify(a.native_dir),indent=2));return
    key=bytes.fromhex(os.environ.get('SNOWFLAKE_KEY_HEX') or getpass.getpass('256-bit key (hex): '))
    m=json.loads(fetch(a.base_url,'manifest.json'));header_validate(m['header']);blobs={name(r):fetch(a.base_url,name(r)) for r in range(N)}
    data=open_packet(m,blobs,key)
    with a.out.open('xb') as f:f.write(data)
    print('Authenticated archive recovered:',a.out, len(data),'bytes; SHA-256:',sha(data))
if __name__=='__main__':main()
