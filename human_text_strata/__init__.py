"""Four-era pre-1925 parallel-text dip-stick hub and Kaleidoscope sparse prior verifier."""

from .core import (
    ERA_REPOS,
    FRM_MAIN_REPO,
    UNLV_THESIS_REPO,
    cosine_sim,
    gutenberg_cone_monotonic,
    kaleidoscope_centroid,
    route_slide_bank,
    verify_all_4_era_vaults,
)

__all__ = [
    "ERA_REPOS",
    "FRM_MAIN_REPO",
    "UNLV_THESIS_REPO",
    "cosine_sim",
    "gutenberg_cone_monotonic",
    "kaleidoscope_centroid",
    "route_slide_bank",
    "verify_all_4_era_vaults",
]
