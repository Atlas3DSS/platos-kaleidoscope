"""Pure-stdlib Kaleidoscope multi-witness centroid, two-sided Gutenberg cone, and 4-era auditor."""

from __future__ import annotations

import hashlib
import json
import math
import pathlib
from typing import Any, Dict, List, Sequence, Tuple

FRM_MAIN_REPO = "https://github.com/Atlas3DSS/frm-tools"
UNLV_THESIS_REPO = "https://github.com/Atlas3DSS/unlv-masters-thesis"

ERA_REPOS: List[Dict[str, str]] = [
    {
        "era_id": "ERA01",
        "span": "~3000 BCE - 1000 BCE",
        "repo": "https://github.com/Atlas3DSS/era-01-cuneiform-bronze",
        "study_id": "PVFT-ERA01-CUNEIFORM-BRONZE-01",
        "role": "Left-tail witness-erosion / broken-tablet lacuna horizon (Gilgamesh, Hammurabi, Book of the Dead, Ptah-Hotep).",
    },
    {
        "era_id": "ERA02",
        "span": "~1000 BCE - 1 CE",
        "repo": "https://github.com/Atlas3DSS/era-02-axial-classical",
        "study_id": "PVFT-ERA02-AXIAL-CLASSICAL-01",
        "role": "Six-witness Odyssey gradient (1616-1900), Dhammapada, 3-lang Gita, Tao Te Ching (ZH+EN), I Ching, and Kaleidoscope LOTO test.",
    },
    {
        "era_id": "ERA03",
        "span": "~1 CE - 1450 CE",
        "repo": "https://github.com/Atlas3DSS/era-03-manuscript-codex",
        "study_id": "PVFT-ERA03-MANUSCRIPT-CODEX-01",
        "role": "Manuscript stemmata: Bible strictly <= KJV 1611 (Vulgate/Douay/KJV), Quran (Sale/Rodwell), Diamond Sutra, Vedanta-Sutras.",
    },
    {
        "era_id": "ERA04",
        "span": "1450 CE - 1925 CE",
        "repo": "https://github.com/Atlas3DSS/era-04-gutenberg-print-horizon",
        "study_id": "PVFT-ERA04-GUTENBERG-PRINT-HORIZON-01",
        "role": "Two-sided Gutenberg noise cone, 0.8B micro-kernel -> 3B/4B/7B monolith slide-bank router, and INT4/INT3 sensitivity dip-stick.",
    },
]


def _l2_normalize(v: Sequence[float]) -> List[float]:
    """Return L2-normalized vector."""
    norm = math.sqrt(sum(x * x for x in v))
    if norm <= 1e-12:
        return [0.0 for _ in v]
    return [x / norm for x in v]


def cosine_sim(a: Sequence[float], b: Sequence[float]) -> float:
    """Compute cosine similarity between two equal-length vectors."""
    if len(a) != len(b):
        raise ValueError("Vectors must have identical length.")
    an = _l2_normalize(a)
    bn = _l2_normalize(b)
    return sum(x * y for x, y in zip(an, bn))


def kaleidoscope_centroid(witness_vectors: Sequence[Sequence[float]]) -> List[float]:
    """Compute the L2-normalized mean centroid across m orthogonal witness vectors."""
    if not witness_vectors:
        raise ValueError("At least one witness vector is required.")
    dim = len(witness_vectors[0])
    normed = [_l2_normalize(w) for w in witness_vectors]
    avg = [sum(w[i] for w in normed) / len(normed) for i in range(dim)]
    return _l2_normalize(avg)


def gutenberg_cone_monotonic(left_cosines: Sequence[float], right_cosines: Sequence[float]) -> bool:
    """Return True iff both left (lacuna) and right (bloat) wings decay strictly monotonically."""
    if len(left_cosines) < 2 or len(right_cosines) < 2:
        raise ValueError("Each wing must contain at least 2 noise levels.")
    left_ok = all(left_cosines[i] > left_cosines[i + 1] for i in range(len(left_cosines) - 1))
    right_ok = all(right_cosines[i] > right_cosines[i + 1] for i in range(len(right_cosines) - 1))
    return left_ok and right_ok


def route_slide_bank(query_vec: Sequence[float], bank_centroids: Dict[str, Sequence[float]]) -> Tuple[str, float]:
    """Route a projected query vector to the nearest Era Slide Bank by cosine similarity."""
    if not bank_centroids:
        raise ValueError("bank_centroids must be non-empty.")
    best_name = ""
    best_sim = -2.0
    for name in sorted(bank_centroids.keys()):
        sim = cosine_sim(query_vec, bank_centroids[name])
        if sim > best_sim:
            best_sim = sim
            best_name = name
    return best_name, best_sim


def verify_all_4_era_vaults(evidence_dir: pathlib.Path) -> Dict[str, Any]:
    """Verify exact 1:1 PREREG SHA-256 linkage across all 4 era vaults in evidence_dir."""
    preregs: Dict[str, str] = {}
    for p in sorted(evidence_dir.glob("PREREG_ERA*.json")):
        preregs[hashlib.sha256(p.read_bytes()).hexdigest()] = p.name

    checked: List[Dict[str, Any]] = []
    for r in sorted(evidence_dir.glob("pvft_era*_results.json")):
        data = json.loads(r.read_text(encoding="utf-8"))
        pin = data.get("prereg_sha256", "")
        if pin not in preregs:
            raise ValueError(f"{r.name}: prereg_sha256 {pin!r} does not match any bundled PREREG.")
        if data.get("certifies_zero_unknowns") is not False:
            raise ValueError(f"{r.name}: certifies_zero_unknowns must be strictly False.")
        checked.append(
            {
                "study_id": data.get("study_id"),
                "results_file": r.name,
                "prereg_file": preregs[pin],
                "prereg_sha256": pin,
                "n_pass": data.get("n_pass"),
                "n_total": data.get("n_total"),
                "verdicts": data.get("verdicts", {}),
            }
        )
    if len(checked) != len(preregs):
        raise ValueError("PREREG and result vault counts must match 1:1.")
    return {"certifies_zero_unknowns": False, "n_eras": len(checked), "studies": checked}
