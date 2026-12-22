# Plato's Kaleidoscope: Four-Era Dip-Stick & Sparse Human Prior Hub

## L0

[Reid](https://github.com/conorreid/symposion) crosses Ancient Greek and Classical Chinese. [Fung & Omidvar](https://arxiv.org/abs/2612.12233) vary the training corpus. We kept the passage and changed its translator. Pooling helped on average and hurt on some witnesses (`att-3aecfa91`). [Check our strongest comparator](https://github.com/Atlas3DSS/platos-toolkit#three-offline-checks).


<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

> **Credit first ([ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md)):** Strictly ancient/pre-1925 public-domain Project Gutenberg translations (zero modern celebrity, swami, televangelist, or post-1980 prose). [Plato family](https://github.com/Atlas3DSS/platos-toolkit) parent hub tying 4 era repos to [frm-tools](https://github.com/Atlas3DSS/frm-tools), [unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis), [quotient-manifold-bridges](https://github.com/Atlas3DSS/quotient-manifold-bridges), and [frm-experiment-viewer](https://github.com/Atlas3DSS/frm-experiment-viewer).

## Four eras, 970 passages, seven of eleven gates met

- [Odyssey](evidence/pvft_era02_axial_classical_01_results.json). Hold out one translation, average the other five and compare with a single witness. Mean top-one retrieval rose by `6.4` to `11.9` percentage points across four models. For Leconte on Qwen3.5-0.8B it fell from `18.33%` to `16.67%`.
- [Manuscript comparison](evidence/pvft_era03_manuscript_codex_01_results.json). Douay was closer to the Vulgate than the KJV on all four models. A distance cannot identify a translator's source.
- [Era comparison](evidence/pvft_era04_gutenberg_print_horizon_01_results.json). At `N=36` the mixed bank scored `26.94%`. The best single era reached `24.44%` and the three averaged `16.67%`. E4_G2 routing missed its gate. The `k=64` cross-model tests in eras 1 through 3 also failed (`27.64%`, `27.25%`, `23.11%` respectively).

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
