import json
import math
from fractions import Fraction

ell = 2
crude = Fraction(5, 4)
value_cost = 9 * crude
f = 3
rank = 2
balanced = 10 * f * rank * crude
selmer = (10 * f * rank + 1) * crude
out = {
    "label": "toy only, not an existence or nonvacuity witness",
    "ell": ell,
    "crudeUnit": str(crude),
    "crudeUnit_decimal": float(crude),
    "eight_c_plus_eta": str(value_cost),
    "eight_c_plus_eta_decimal": float(value_cost),
    "balanced_base_10_f_rank_c": str(balanced),
    "selmer_10_f_rank_plus_1_c": str(selmer),
    "selmer_decimal": float(selmer),
    "ratio_lower_norm_ell_pow_minus_9c": 2.0 ** (-float(value_cost)),
    "inverse_ratio_upper_exp_9c_log_ell": math.exp(float(value_cost) * math.log(2.0)),
    "ell_pow_9c": 2.0 ** float(value_cost),
}
with open("twist_toy.json", "w", encoding="utf-8") as handle:
    json.dump(out, handle, indent=2)
    handle.write("\n")
print(json.dumps(out, indent=2))
assert balanced == 75
assert selmer == Fraction(305, 4)
assert value_cost == Fraction(45, 4)
