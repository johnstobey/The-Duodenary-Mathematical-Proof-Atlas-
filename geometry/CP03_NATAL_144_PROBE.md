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

## Correspondence note (hypothesis, not claim)

The interchange `fine_144` frame values ∈ [0,144) share modulus with
the natal cipher space ∈ [0,144). Same cardinality; semantics
unverified — flagged for the record, not asserted.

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

## Limits

One of sixteen matrices analyzed (G1/A, before-transformation); the
seven sibling branches and all after-matrices are unexamined. Sector
uniformity is hash-constructed, so independence cannot be read as a
semantic discovery — only as confirmation that the product structure
is real and non-degenerate.
