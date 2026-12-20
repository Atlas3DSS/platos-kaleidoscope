# Human Text Strata: Four-Era Dip-Stick & Kaleidoscope Hub

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

> **Credit first ([ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md)):** Strictly ancient source texts and pre-1925 public-domain Project Gutenberg translations (zero modern celebrity, swami, televangelist, New-Age, or post-1980 prose). Plain-English parent hub tying 4 chronological era repos back to [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools), [Atlas3DSS/unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis), [Atlas3DSS/quotient-manifold-bridges](https://github.com/Atlas3DSS/quotient-manifold-bridges), and [Atlas3DSS/frm-experiment-viewer](https://github.com/Atlas3DSS/frm-experiment-viewer).

## Plain-English Overview

Four-era **constant-semantics calibration bank** (`~3000 BCE` to `1925 CE`) tested deterministically on `0.8B`, `3B`, `4B`, and `7B` (`970` passages, `7/11` PASS, `att-3aecfa91`):

- **Kaleidoscope Sparse Prior (`E2_G2`, `E4_G3 PASS`):** Averaging orthogonal pre-1925 translations cancels single-translator bias on `4/4` models (*Odyssey* LOTO `+6.4` to `+11.9 pp`); matched-`N=36` multi-era calibration beats every single era on unseen canons (**`26.94%` vs `16.67%` = `1.62x`**).
- **Stemma & Two-Sided Cone (`E3_G1/G2`, `E4_G1 PASS`):** *Douay 1582* sits closer to *Vulgate* than *KJV 1611* on `4/4` models (`4B` `95.5%` Latin->English); left erasure cuts `2x-3x` harder than right bloat.
- **Honest Breaks (`4/11 FLOP`):** Zero-shot cross-era `k=64` transfer hit `23.1%-27.6%` (`A1` curvature); `0.8B->monolith` era routing flatlined at `51.45%`.

## Target System & Reproduce

POSIX, Linux, macOS, or Windows with Python `3.10+`, CPU-only, stdlib-only.

```bash
sha256sum --strict -c SHA256SUMS.txt
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
python3 -B -m human_text_strata.cli audit-evidence
python3 -B -m human_text_strata.cli list-eras
```

## Technical Reference

- [CENTAUR.md](CENTAUR.md): Links to all 4 era repos, cutoff rules, and cross-era slide-bank architecture.
- [AGENT.md](AGENT.md): Python API, CLI commands, and 4/4 `evidence/` SHA schema.
- [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md), [LICENSE](LICENSE), [SHA256SUMS.txt](SHA256SUMS.txt).

## What We Cannot Say

This hub tests a falsifiable calibration hypothesis across 4 models on pre-1925 excerpts; passing these checks cannot certify zero unknown confounds, cannot replace primary paleography or philology, and does not prove that sparse multi-era priors eliminate every downstream bias.

- `certifies_zero_unknowns: false`
