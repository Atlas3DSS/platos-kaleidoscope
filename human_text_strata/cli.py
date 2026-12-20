"""CLI entry point for human-text-strata."""

from __future__ import annotations

import argparse
import json
import pathlib
from typing import List, Optional

from .core import ERA_REPOS, cosine_sim, kaleidoscope_centroid, verify_all_4_era_vaults

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def main(argv: Optional[List[str]] = None) -> int:
    """Parse CLI arguments and dispatch subcommands."""
    parser = argparse.ArgumentParser(prog="human-text-strata")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list-eras", help="List all 4 chronological era repositories tied to this hub.")
    sub.add_parser("audit-evidence", help="Verify 4/4 bundled era PREREG SHA-256 links.")
    sub.add_parser("kaleidoscope-demo", help="Verify orthogonal witness noise cancellation on synthetic vectors.")

    args = parser.parse_args(argv)
    if args.cmd == "list-eras":
        print(json.dumps({"certifies_zero_unknowns": False, "eras": ERA_REPOS}, indent=2))
        return 0
    if args.cmd == "audit-evidence":
        print(json.dumps(verify_all_4_era_vaults(REPO_ROOT / "evidence"), indent=2))
        return 0
    if args.cmd == "kaleidoscope-demo":
        truth = [1.0, 0.0, 0.0, 0.0]
        witnesses = [
            [0.8, 0.6, 0.0, 0.0],
            [0.8, -0.6, 0.0, 0.0],
            [0.8, 0.0, 0.6, 0.0],
            [0.8, 0.0, -0.6, 0.0],
        ]
        single_mean = sum(cosine_sim(w, truth) for w in witnesses) / len(witnesses)
        cent = kaleidoscope_centroid(witnesses)
        kal_sim = cosine_sim(cent, truth)
        print(
            json.dumps(
                {
                    "certifies_zero_unknowns": False,
                    "single_witness_mean_cos": round(single_mean, 6),
                    "kaleidoscope_centroid_cos": round(kal_sim, 6),
                    "cancellation_gain": round(kal_sim - single_mean, 6),
                },
                indent=2,
            )
        )
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
