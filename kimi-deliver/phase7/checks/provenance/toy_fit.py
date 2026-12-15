import json
import math
from pathlib import Path


def v_p(n, p):
    assert n > 0
    out = 0
    while n % p == 0:
        out += 1
        n //= p
    return out

# Formula toy only. These are small independent inputs, not admissible Data and
# not a witness for the odd-Sha theorem or the global finite-prime scale bounds.
p = 2
h2 = 1
f = 1
m = 1
k = 1
b1 = 1
g_prod = 2
chosen_group_order = 2
odd_integer = 2

left = max(0, b1 - 30 * h2**3)  # natural-number truncated subtraction
right = b1 + 30 * h2**3
factors = list(range(left + 1, right + 1))
product = math.prod(factors)
lambda_integer = math.factorial(2 * b1) * product ** (h2**3)
lambda_loss = v_p(lambda_integer, p)
loss = 10**6 * ((m / k) * (b1 * v_p(g_prod, p) + lambda_loss))
crude = v_p(chosen_group_order, p) + (1 / 2) ** p
row_budget = h2**27 * (crude + v_p(odd_integer, p)) + 4 * f * loss
gamma = row_budget * math.log(p)
ratio_local = 9 * crude * math.log(p)
good_lift_dimension = 2
good_lift_rank = 1
good_lift_exponent = good_lift_dimension * (good_lift_rank * gamma)
rank_one_exponent = 1 * (1 * gamma)

# Independent finite valuation and geometric checks on T = {2, 3, 5}.
T = (2, 3, 5)
a = 60
valuation_sum = sum(v_p(a, ell) * math.log(ell) for ell in T)
geometric_sum = sum((1 / 2) ** ell * math.log(ell) for ell in T)

assert factors == list(range(1, 32))
assert lambda_loss == 27
assert row_budget == 112000002.25
assert gamma < 10**8
assert ratio_local < 8
assert good_lift_exponent == 2 * gamma
assert rank_one_exponent == gamma
assert abs(valuation_sum - math.log(60)) < 1e-14
assert geometric_sum < 2

result = {
    "label": "formula toy, not admissible Data and not a global proof",
    "prime": p,
    "interval": [left, right],
    "factor_count": len(factors),
    "lambda_integer_formula": "2! * (31!)^1",
    "v_2_lambda_integer": lambda_loss,
    "loss": loss,
    "crudeUnit_at_2": crude,
    "v_2_odd_integer": v_p(odd_integer, p),
    "rowBudget_at_2": row_budget,
    "gamma_equals_rowBudget_log_2": gamma,
    "toy_denominator_cap": 100000000,
    "good_lift_dimension": good_lift_dimension,
    "good_lift_rank": good_lift_rank,
    "good_lift_exponent": good_lift_exponent,
    "rank_one_exponent": rank_one_exponent,
    "ratio_local_exponent": ratio_local,
    "toy_ratio_cap": 8,
    "valuation_toy_T": T,
    "valuation_toy_a": a,
    "valuation_sum": valuation_sum,
    "log_60": math.log(60),
    "geometric_sum": geometric_sum,
    "geometric_cap": 2,
}
Path("toy_fit.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
