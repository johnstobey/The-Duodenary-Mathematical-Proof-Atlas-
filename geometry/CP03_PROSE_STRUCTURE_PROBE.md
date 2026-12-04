# CP-03 prose-structure probe — Lesson 24 golden-ratio finding

Date: 2026-12-03 · Method: corpus-wide syllable/word-ratio scan ·
Result: **NEGATIVE — signal is chance (multiple-comparisons artifact)**

## The claim under test

`docs/PROSE_STRUCTURE_FINDING.md` (z12z/Recursiverse/Machine, committed
2026-11-30 by johnstobey): Tobey Lesson 24 (online edition) contains a
sentence whose syllable-to-word ratio sits 0.610% above the golden ratio
φ = 1.618034, with a grammatical pivot at a duodenary-adjacent token
position. Author framing: "numerical proximity motivates a corpus
hypothesis."

## Reproduction

The sentence was located exactly as described, in all three local
editions (`online/tobey.24.html`, canonical `lesson_24.txt`,
`Tobey_Astrology_Course_24_Lessons_CLEAN.txt`):

> "The word of God can be misinterpreted and probably always has been,
> except in the case of those who have discovered beautiful
> mathematical…"

Verified: 43 alphabetic word tokens ✓, pivot `except` at token 13 ✓
(12 before, 30 after). Reported 70 syllables → ratio 1.627907.
Independent recount gives 71 syllables (ratio 1.651163): a one-syllable
convention difference. Reported numbers are internally consistent;
the sentence is accurately reported.

## Corpus-wide test

Scan: 49 corpus files (all 24 online lessons, canonical lesson files,
merged clean course, v2.0 clean bundle) → **19,441 sentences**
(≥10 alphabetic tokens each). Per-sentence syllable/word ratio under
a standard vowel-group heuristic with silent-e adjustment.

| Metric | Value |
|---|---|
| Sentences within ±0.61% of φ | **559** |
| Expected under empirical null (Normal fit) | ~594 |
| Closest corpus approach to φ | 0.024% (25× closer than target sentence) |
| Target sentence distance | 0.610% — and *outside* the band under the recount convention |

## Verdict

The Lesson-24 sentence is not anomalous. ~2.9% of all corpus sentences
land within the same band; several land far closer to φ. Single-
sentence golden-ratio proximity is a multiple-comparisons artifact.
This is the fourth executed negative in the CP-03 falsification series
(image hue, sector geometry, source-text vocabulary, prose structure).

The author's hedged framing ("motivates a corpus hypothesis") was
correct — and the corpus test now answers it: no signal survives.

## Multi-corpus control (2026-12-04)

The same scan was run against independent control corpora to test
whether φ-proximity is Tobey-specific or generic English prose:

| Corpus | Sentences | Mean ratio | SD | In-band | Expected | Closest to φ |
|---|---|---|---|---|---|---|
| legal patents (orkid/legal, 4 docs) | 83 | 2.277 | 0.396 | 0 | ~0 | 5.9% |
| Cavazos v Abdul-Ghani petition (filing) | 913 | 1.781 | 0.264 | 23 | 22.5 | 0.024% |
| THE-CAVAZOS-LINE-2.0.0 (344pp) | 3,373 | 1.522 | 0.282 | 63 | 89.0 | 0.024% |
| Cavazos blog + packet | 113 | 1.689 | 0.407 | 6 | ~2 | 0.164% |
| Gutenberg control (6 books, archive.org mirror) | 42,336 | 1.432 | 0.204 | 894 | ~1079 | **0.003%** |
| Tobey course (prior scan) | 19,441 | 1.542 | 0.246 | 559 | ~594 | 0.024% |

Findings:

- **φ-proximity is ubiquitous.** Every corpus produces in-band
  sentences at approximately chance rates; the 89-word Gutenberg
  sentence sits 0.003% from φ — closer than anything in Tobey.
- **Register shifts the baseline but not the artifact.** Patent
  language is genuinely syllable-dense (mean 2.28, zero in-band);
  legal filing prose sits at 1.78; narrative nonfiction (Cavazos
  Line) at 1.52 — nearly identical to Tobey's 1.54. The φ-band is
  reachable from every register.
- **The Cavazos Line mean (1.522) vs Tobey (1.542)** — the two
  narrative corpora share a ratio profile, consistent with similar
  prose era/style. Neither is anomalous.

Verdict unchanged and strengthened: single-sentence golden-ratio
proximity carries no signal in ANY tested corpus. The Lesson-24
"finding" is a multiple-comparisons artifact, now falsified against
three independent control corpora including a 42k-sentence literary
baseline.

## Honest caveats

- Syllable counting is convention-dependent; a dictionary-based count
  matching "the report's pronunciation convention" could shift
  individual ratios by ~1 syllable. The corpus-level conclusion does
  not depend on this: 559 in-band sentences is overwhelming regardless.
- The scan covers the Tobey course corpus in tobey-memory v7 baseline
  + bundle source course. Other Tobey editions (Bonnie Hill online
  scrape variants) were not separately scanned; sentence text is
  edition-stable per the reproduction check.
- This falsifies the *single-sentence proximity* claim as evidence.
  A distribution-level anomaly (e.g., systematic φ-clustering across
  all lessons vs. shuffled syllable assignments) remains formally
  open but is a different, weaker hypothesis.
