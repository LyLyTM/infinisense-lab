"""Print the audit tables. Standard library only."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from fractions import Fraction
from infinisense_lab import *

print("== Evidence budget ==")
print(f"slots={IMAGE_SLOTS} reserved={RESERVED_RERANK_SLOTS} free={free_slots()} "
      f"tokens/image={TOKENS_PER_IMAGE} budget={evidence_budget_tokens()} "
      f"reserved_share={reserved_fraction()}={float(reserved_fraction()):.4f}")
for crops in (1, 2, 3, 6, 12):
    print(f"toy crops={crops}: slot share if charged = {crop_budget_share(crops)}")

print("\n== MemEye: implied best baseline and error cut ==")
for name, score, gain in (("EM", MEMEYE_EM, EM_GAIN), ("judged", MEMEYE_JUDGED, JUDGED_GAIN)):
    base = implied_baseline(score, gain)
    print(f"{name}: score={float(score)*100:.1f} gain=+{float(gain)*100:.1f} "
          f"implied_baseline={float(base)*100:.1f} "
          f"error {float(1-base)*100:.1f}->{float(1-score)*100:.1f} "
          f"cut={error_cut(base, score)}={float(error_cut(base, score))*100:.2f}%")

print("\n== Metric gap EM - judged ==")
print(f"backbone1 {float(metric_gap(MEMEYE_EM, MEMEYE_JUDGED))*100:.1f} pts, "
      f"backbone2 {float(metric_gap(BACKBONE2_EM, BACKBONE2_JUDGED))*100:.1f} pts, "
      f"implied baseline {float(metric_gap(Fraction(815,1000), Fraction(726,1000)))*100:.1f} pts")
print(f"backbone2 deltas: EM {float(BACKBONE2_EM-MEMEYE_EM)*100:+.1f}, "
      f"judged {float(BACKBONE2_JUDGED-MEMEYE_JUDGED)*100:+.1f}")

print("\n== Toy Wilson 95% (no denominator in abstract) ==")
for n in (100, 200, 500, 1000, 2000):
    a = wilson_interval(0.890, n)
    b = wilson_interval(0.815, n)
    overlap = a[0] < b[1]
    print(f"n={n}: InfiniSense EM [{a[0]*100:.1f},{a[1]*100:.1f}] "
          f"baseline [{b[0]*100:.1f},{b[1]*100:.1f}] overlap={overlap}")
