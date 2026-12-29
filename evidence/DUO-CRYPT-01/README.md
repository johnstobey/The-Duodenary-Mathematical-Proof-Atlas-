# DUO-CRYPT-01 — encrypted Snowflake mathematical evidence

This is a public ciphertext-only delivery on an isolated branch. The decryption key is delivered separately to the owner. The payload is the complete original mathematical evidence ZIP (9,990,036 plaintext bytes), including the original Snowflake font, generator and receipts, harmonic-lock records, Russian Doll evidence, course geometry, original spacetime archive and finite quantum-gravity/planetary replay material. No plaintext source archive or personal ephemeris data is exposed here.

## Single command for a code-enabled reader

Use the raw directory corresponding to the **pinned commit** of this README. Download `duo_crypt.py` and execute it with Python 3 and the `cryptography` package. Supply the separately provided 64-character hexadecimal key via a secure prompt (or environment variable `SNOWFLAKE_KEY_HEX`). Do not publish the key or place it in the URL. Example from the repository checkout:

```sh
python duo_crypt.py decrypt --base-url . --out Snowflake-Evidence.zip
```

Remote use: pass the raw.githubusercontent.com URL of this exact directory instead of `.`. It retrieves the public manifest and twelve sector files itself. A web-only LLM without code execution and network retrieval cannot decrypt this package from its URL. The owner can share the link and key with an intended reader; once that reader has the key and plaintext, this scheme cannot enforce downstream confidentiality or revoke access.

## Structural construction

The carrier is Z/12Z × Z/12Z, not Z/144Z. Each ring coordinate is recovered from its Z/4Z and Z/3Z residues by CRT, k=(9e+4m) mod 12. The canonical traversal enumerates square-first residues R, then moves within each winding r in the displaced frame c=(k+r) mod 12. Inverse i=12 index_R(r)+index_R(c−r mod 12). Exactly 144 addresses; both cyclic axes close on reciprocal traversal. The header commits to the packet identifier, geometry/profile and archive length. Each address receives a distinct HKDF-SHA256-derived key, with AES-256-GCM encrypting the associated archive interval using its own random nonce and authenticated header/address/interval. Each of twelve files carries twelve sealed records. The manifest records sector digests. These digests detect accidental corruption; authentication tags protect against adversarial edits, including recomputed public digests.

The geometry is a native coordinate, organization and reconstruction layer, not a proven stand-alone cipher. Confidentiality and malicious-tamper resistance rely on AES-GCM, secret key custody and HKDF. No claim is made of greater security than the underlying primitives or of post-quantum security. The native kernel is inside the encrypted source ZIP; its exact Git blobs, 48-algorithm registry and selected typed operations were checked in the preparation run. After decryption, run `python duo_crypt.py verify-geometry --native-dir /path/to/extracted/native-kernel` to reproduce these finite structural checks. `RECEIPT.json` records test results, not a theorem of universal security.

After extraction, read the evidence archive README. Run its `REPLAY_EVIDENCE.py` (see that archive's dependencies and scope). Extract `font/Snowflake-Transmutation.zip` and replay its master script independently if desired. The evidence preserves both verified propositions and limitations.
