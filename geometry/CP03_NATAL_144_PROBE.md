# CP-03 addendum — natal pipeline probe: what is the source's 144-fold?

Date: 2026-11-28 · Agent: jjcav84/Devin

## Question

The Atlas `(k,h)` frame is a Z/12 × Z/12 product — 144 pairs. The
source-text probe established the Tobey material contains no hue
vocabulary, but left open *what its actual 12×12 structure is*. The
natal pipeline outputs in `tobey-memory/bundle/Prior_Natal_Pipeline/`
implement a deterministic cipher engine over the course corpus — the
right place to answer it.

## Sources

- `z12mem/natal/TECHNICAL_SPEC.md` — pipeline spec (Rust orchestrator +
  SBCL Lisp transforms + SWI-Prolog structural report)
- `full_run_output/natal_report.txt` — run manifest (course sha
  `da4899f2…`, classifier `12BUCKET-V2-LISP`, 18,039 sentences)
- `full_run_output/state/selections_G1_A.md` — 12×12 selection matrix
  (analyzed quantitatively below)
- `full_run_output/state/G1A_*.sexp` — per-pass sector assignments

## The source system's actual 144-fold structure

1. **Z/144 cipher arithmetic.** Chart cipher:
   `cipher = floor(absdeg) × house mod 144`; station composition
   `cipher_station(a,b) = (a × b) mod 144`. Planet ciphers occupy
   0–143 — a genuine mod-144 space.
2. **144-cell selection grid.** "Each of the 12 function buckets is
   crossed with all 12 sectors for both initial and destination sector,
   yielding 144 cells per phase (288 total per chart/mechanism pair)."
   Eight branch pairs: G1/G2a/G2b/G3 × mechanisms A/B.
3. **The two axes**: sector ∈ Z/12 (sentence hash → fmix32 → mod 12,
   evolved per pass by chart-key mechanism) × function ∈ 12 classes
   (CONDITIONAL/BRANCH, INSTRUCTION/COMMAND, CAUSAL,
   DEFINITION/MAPPING, NEGATION/INVERSION, ENUMERATION/INDEX,
   COMPARISON/RELATION, TEMPORAL/TRANSITION, EXAMPLE/INSTANTIATION,
   QUESTION/QUERY, CITATION/REFERENCE, NARRATIVE/CONTAINER).

So the source's 144 = **function(12) × sector(12)** — not
sector × hue.

## Executed analysis — G1/A before-matrix (18,039 sentences)

Parsed the published 12×12 count matrix and tested independence:

| Statistic | Value |
|---|---|
| χ² (function × sector) | 132.0 |
| dof | 121 |
| p-value | **0.233 — independent** |
| Cramér's V | 0.026 |
| Per-function sector entropy | 2.97–3.58 bits (max 3.585) |

Function class carries **no information** about sector assignment, and
vice versa. (EXAMPLE/INSTANTIATION's lower entropy is small-count
sparsity — 0–6 per cell — not sector preference.)

**Honest caveat:** sector assignment is hash-derived
(SHA-256 → FNV-1a → fmix32 → mod 12), uniform by construction; the
observed independence is therefore partly mechanical. What the matrix
establishes is the system's *actual output structure*: a product of
two empirically independent Z/12 axes.

## Correspondence note — RESOLVED: falsified

The interchange `fine_144` frame values ∈ [0,144) share modulus with
the natal cipher space ∈ [0,144). Traced to ground: the z12x fixture
(`geometry_ir_baseline.z12x`) is **synthetic** — `provenance
"computed_from_Z12Z"`, vendored from `jjcav84/tobey-three-language`,
`source-image-bytes-used false`. `z12x_reader.antipode_envelopes`
computes `fine_144 value = target_sector × 12` — the 12 emitted values
are {0,12,24,…,132}, sector origins only. Natal ciphers are
`floor(absdeg)×house mod 144` — arbitrary residues 0–143. The modulus
match is **coincidence**: 12×12 products appear throughout this
ecosystem (sectors×fine-units, function×sector, degree×house) as
independent constructions. Hypothesis closed — negative.

## Verdict

The `(k,h)` pair space is **structurally faithful but semantically
mislabeled**:

- The product-of-two-independent-Z/12-axes shape matches the source's
  real (function, sector) grid — including the empirical independence.
- The hue interpretation of axis-2 remains falsified (three channels:
  image pixels, image geometry, source text).
- **If the frame ever re-grounds axis-2, FUNCTION is the
  source-supported candidate**: the 12BUCKET-V2 taxonomy is
  deterministic, implemented, and produces the source's actual 144-cell
  distribution over 18k sentences.

## Full sweep — all 16 matrices (added same day)

Ran the independence test across every selections matrix in
`full_run_output/state/` (8 branches × before/after):

| Matrix set | χ² | p | Reading |
|---|---|---|---|
| All 8 × before | 132.0 | 0.233 | identical — same hash-derived initial assignment, as expected |
| All 4 × B-after | 132.0 | 0.233 | identical — mechanism B (`p'=(p+R[p]) mod 12`) is a per-column permutation, preserving χ² exactly |
| All 4 × A-after | degenerate | — | **mechanism A collapses sectors 12→{3,4,6,8}** — chart-specific patterns |

Mechanism A's after-matrix sector totals (nonzero sectors only):

| Branch | Populated sectors | Totals |
|---|---|---|
| G1/A | 3 of 12 | 14945, 1579, 1515 (83% in sector 0) |
| G2a/A | 6 of 12 | 2993, 1579, 1435, 9038, 1515, 1479 |
| G2b/A | 4 of 12 | 5880, 1435, 9245, 1479 |
| G3/A | 8 of 12 | 7434, 1579, 1489, 1435, 1608, 1515, 1500, 1479 |

Every A-after matrix is degenerate — at most 8 of 12 sectors
populated, nine-or-fewer always empty — but the collapse pattern is
**chart-specific**, tracking each chart's planet-cipher residues. The
chart-key transform (`cipher_station(cipher,1+p) mod 144 → mod 12`,
antipode fallback) maps onto few effective residues for this
corpus/chart family. Per the spec, the antipode fallback and 1-based
multiplier are engine choices "because the cited arithmetic source
does not define a complete course transformation" — the collapse is
engine behavior, not source semantics. Any future function×sector
analysis must use before- or B-after matrices; A-after is degenerate
by construction.

## Limits

Sector uniformity is hash-constructed, so independence cannot be read
as a semantic discovery — only as confirmation that the product
structure is real and non-degenerate. All 16 matrices were parsed and
tested; A-after collapse patterns verified cell-by-cell for all four
charts (table above).
