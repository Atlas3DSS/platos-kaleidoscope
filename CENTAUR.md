# CENTAUR Protocol: Plato's Kaleidoscope Four-Era Slide Banks & Cutoff Discipline

This plain-English hub (`Atlas3DSS/platos-kaleidoscope`, part of the [Plato family](https://github.com/Atlas3DSS/platos-toolkit)) coordinates four standalone chronological era repositories, all tied directly back to [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools) and [Atlas3DSS/unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis) (Tracks `01B`, `02`, `06`, and `07`).

## 1. Linked Chronological Era Repositories

| Era | Span | Standalone Repository | Study ID & Verdict (`att-3aecfa91`) | Key Measured Finding |
|---|---|---|---|---|
| **Era 01** | `~3000-1000 BCE` | [Atlas3DSS/era-01-cuneiform-bronze](https://github.com/Atlas3DSS/era-01-cuneiform-bronze) | `PVFT-ERA01-CUNEIFORM-BRONZE-01` (`1/2 PASS`) | Monotonic lacuna decay (`4/4` models); cross-era `k=64` break (`27.64%`). |
| **Era 02** | `~1000 BCE-1 CE` | [Atlas3DSS/era-02-axial-classical](https://github.com/Atlas3DSS/era-02-axial-classical) | `PVFT-ERA02-AXIAL-CLASSICAL-01` (`2/3 PASS`) | 6-witness *Odyssey* Kaleidoscope beats single witness `4/4` (`+6.4` to `+11.9 pp`). |
| **Era 03** | `~1 CE-1450 CE` | [Atlas3DSS/era-03-manuscript-codex](https://github.com/Atlas3DSS/era-03-manuscript-codex) | `PVFT-ERA03-MANUSCRIPT-CODEX-01` (`2/3 PASS`) | *Douay 1582* closer to *Vulgate* than *KJV 1611* on `4/4`; *Quran* `78.6%-92.9%`. |
| **Era 04** | `1450-1925 CE` | [Atlas3DSS/era-04-gutenberg-print-horizon](https://github.com/Atlas3DSS/era-04-gutenberg-print-horizon) | `PVFT-ERA04-GUTENBERG-PRINT-HORIZON-01` (`2/3 PASS`) | Two-sided Gutenberg cone (`4/4`); matched-`N=36` Kaleidoscope `26.94%` vs `16.67%` single-era (`1.62x`); `Llama-3-3B` `3x-5x` higher INT4/INT3 distortion than `Qwen3.5-4B`. |

## 2. Hard Reagent Cutoff Rule (Zero Exceptions)

To isolate clean calibration reagents (accepting meat loss to strip modern pose/noise):
- **Included:** Ancient source texts + strictly pre-1925 public-domain philological/literary orthogonal translations (*Bible* strictly `<= KJV 1611`, plus at most `1978` 1st-ed NIV locally if licensed; zero after).
- **Excluded:** Zero 1970s New-Age/Alan-Watts-era paraphrases, zero 1980s+ ideological churn/backlash, zero televangelists, zero modern swamis, zero religious-nationalist fusions, zero face-on-the-cover celebrity editions. Modern political/historical figures keep only their names and formal logic/game-theoretic invariants outside the dip-stick reagent.
- **Per-Track Calls to Action (Anthropology, Linguistics, The Arts, & Embodied Kinesthetics):** See [CALL_TO_ACTION_KALEIDOSCOPE_HUMAN_PRIOR.md](https://github.com/Atlas3DSS/unlv-masters-thesis/blob/main/01_anthropology_linguistics/CALL_TO_ACTION_KALEIDOSCOPE_HUMAN_PRIOR.md) in `Atlas3DSS/unlv-masters-thesis`. Preserving genuine multi-modality human variance (text, audio, microtonal music, visual art, signing, dance, and micro-kinematics) under community custody is an irreproducible `4-8` bit variance pump that commercial scraping pipelines cannot afford to discover.

## 3. Opt-In Integration Hooks

This hub verifies standalone offline with Python `3.10+` standard library only and imposes no external workflow. Users integrating verified 4-era slide banks or calibration receipts into broader Atlas stacks can optionally inspect [Atlas3DSS/atlas-ingine](https://github.com/Atlas3DSS/atlas-ingine), [Atlas3DSS/atlas-verified-ledger](https://github.com/Atlas3DSS/atlas-verified-ledger), [Atlas3DSS/atlas-decision-966](https://github.com/Atlas3DSS/atlas-decision-966), and [Atlas3DSS/atlas-omni-wallet](https://github.com/Atlas3DSS/atlas-omni-wallet).

- `certifies_zero_unknowns: false`.
