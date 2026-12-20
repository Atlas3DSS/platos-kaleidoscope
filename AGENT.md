# AGENT Contract: API, CLI, & 4-Era Evidence Verification

## 1. Python API (`human_text_strata`)

- `ERA_REPOS`: registry linking all 4 chronological era repositories back to `Atlas3DSS/platos-kaleidoscope`, `Atlas3DSS/platos-toolkit`, `Atlas3DSS/frm-tools`, and `Atlas3DSS/unlv-masters-thesis`.
- `kaleidoscope_centroid(witness_vectors)`: L2-normalized centroid across orthogonal witness embeddings.
- `gutenberg_cone_monotonic(left_cosines, right_cosines)`: validates two-sided monotonicity around the print center.
- `route_slide_bank(query_vec, bank_centroids)`: routes projected queries to the nearest Era Slide Bank.
- `verify_all_4_era_vaults(evidence_dir)`: verifies 4/4 `PREREG_ERA*.json -> pvft_era*_results.json` 1:1 SHA-256 links.

## 2. CLI Subcommands

Entry point: `python3 -B -m human_text_strata.cli <command>`.

| Command | Behavior | Exit Code |
|---|---|---|
| `list-eras` | Prints all 4 chronological era repositories | `0` |
| `audit-evidence` | Verifies 4/4 bundled PREREG SHA-256 pins and verdicts | `0` |
| `kaleidoscope-demo` | Demonstrates orthogonal witness bias cancellation | `0` |

## 3. Reproducibility Verification

Verified baseline (`251190d`, license `LicenseRef-Apache-2.0-WITH-MITNC-1.0` in [LICENSE](LICENSE)): `20` hashed files (`21` tracked total), `3` offline unit tests, and `4/4` era `PREREG -> results` SHA-256 pins verified.

```bash
sha256sum --strict -c SHA256SUMS.txt
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
```

- `certifies_zero_unknowns: false`.
