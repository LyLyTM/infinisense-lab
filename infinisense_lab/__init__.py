"""Exact-arithmetic audit of the numbers in arXiv:2612.44183 abstract.

Abstract-only: no original experiment is reproduced. Toy models are
labelled as such and use Fraction for exactness.
"""
from fractions import Fraction
import math

# --- Census numbers stated in the abstract ---
TOKENS_PER_IMAGE = 1024
IMAGE_SLOTS = 12
RESERVED_RERANK_SLOTS = 2
BASELINES = 8
MEMEYE_EM = Fraction(890, 1000)          # 89.0 exact match
MEMEYE_JUDGED = Fraction(798, 1000)      # 79.8 judged accuracy
EM_GAIN = Fraction(75, 1000)             # +7.5 points over best baseline
JUDGED_GAIN = Fraction(72, 1000)         # +7.2 points over best baseline
BACKBONE2_EM = Fraction(913, 1000)       # 91.3 under second backbone
BACKBONE2_JUDGED = Fraction(786, 1000)   # 78.6 under second backbone
MEM_GALLERY = Fraction(897, 1000)        # 89.7, metric/baseline unstated


def evidence_budget_tokens() -> int:
    return TOKENS_PER_IMAGE * IMAGE_SLOTS


def reserved_fraction() -> Fraction:
    return Fraction(RESERVED_RERANK_SLOTS, IMAGE_SLOTS)


def free_slots() -> int:
    return IMAGE_SLOTS - RESERVED_RERANK_SLOTS


def implied_baseline(score: Fraction, gain: Fraction) -> Fraction:
    """Best-baseline score implied by a printed score and printed gain."""
    return score - gain


def error_cut(baseline: Fraction, score: Fraction) -> Fraction:
    """Fraction of the baseline's error removed by reaching `score`."""
    return ((1 - baseline) - (1 - score)) / (1 - baseline)


def metric_gap(em: Fraction, judged: Fraction) -> Fraction:
    return em - judged


def rounded_difference_interval(a_pct: Fraction, b_pct: Fraction):
    """Interval for the true difference given both printed to 0.1 pt.

    Each printed value x means the true value is in [x-0.05, x+0.05).
    Returns (low, high) in percentage points, high exclusive.
    """
    half = Fraction(5, 100)
    return (b_pct - half) - (a_pct + half), (b_pct + half) - (a_pct - half)


def crop_budget_share(crops: int) -> Fraction:
    """Toy: share of the 12-slot budget if each Zoomer crop also costs a slot.

    The abstract does not say whether an appended crop is charged a slot
    or the 1,024 tokens; this only prices the possibility.
    """
    return Fraction(crops, IMAGE_SLOTS)


def wilson_interval(p: float, n: int, z: float = 1.959964):
    """Toy Wilson 95% interval; the abstract gives no denominator."""
    d = 1 + z * z / n
    centre = p + z * z / (2 * n)
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - margin) / d, (centre + margin) / d
