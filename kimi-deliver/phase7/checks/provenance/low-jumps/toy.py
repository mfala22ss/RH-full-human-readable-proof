"""Toy arithmetic for ch3-low-jumps. Not a model of the cohomology theorem."""
import json
from fractions import Fraction
from pathlib import Path

p, a, eta, W, b = 101, 3, 1, 2, 150
R = 6 * (a + eta + W)
B = b + W + 2 * a
q = next(q for q in range(10**6) if B <= q * p < B + p)
N = q * p

def vp_int(n):
    if n == 0:
        return 0  # compact padicValInt normalization at zero
    n = abs(n)
    ans = 0
    while n % p == 0:
        ans += 1
        n //= p
    return ans

window = (set(range(-R, R + 1)) | set(range(b - R, b + R + 1)) |
          set(range(-b - R, -b + R + 1)))
multiples = sorted(y for y in window if y % p == 0)
low = list(range(-eta, eta + 1))
far_negative = list(range(-b - W, -b + 1))
interval_sums = {
    str(u): sum(vp_int(n) for n in range(2 * a + eta - u, N))
    for u in low + far_negative
}
# v_p(N!) by Legendre's formula.
fact_val = 0
power = p
while power <= N:
    fact_val += N // power
    power *= p

ns = [4, 2, 5]
rs = [7, 3, 6]
per_letter = []
for i in range(3):
    prev = (i - 1) % 3
    charge = ((2 * a + 1) * ns[i] + 3 * (W + 1) * rs[prev] +
              6 * a * ns[prev])
    per_letter.append(charge)
raw_total = sum(per_letter)
reindexed_total = sum((8 * a + 1) * n + 3 * (W + 1) * r for n, r in zip(ns, rs))
padded_total = 11 * sum((a + 1) * n + (W + 1) * r for n, r in zip(ns, rs))

f, m, rank_L = 5, 4, 7
N0 = 11 * f * (m * (a + 1) + rank_L * (W + 1))
rho, residue_length, O_quotient_length = 6, 2, 3
assert rho == residue_length * O_quotient_length
Zp_length = 12000
assert Zp_length <= N0 * rho
O_length = Fraction(Zp_length, residue_length)
O_bound = N0 * O_quotient_length
normalizer = Fraction(1, 8)

result = {
    "parameters": {"p": p, "a": a, "eta": eta, "W": W, "b": b},
    "hypothesis_checks": {
        "R": R,
        "hb": [R, b],
        "ha_lhs": b + W + eta,
        "ha_rhs": (p - 3) * a,
        "nonzero_multiples_in_gap_windows": [x for x in multiples if x != 0],
    },
    "q_window": {"B": B, "q": q, "q_times_p": N, "upper": B + p},
    "cost_at_E": {
        "low_and_far_negative_interval_valuation_sums": interval_sums,
        "allowed_low_charge": a + 1,
        "full_factorial_valuation": fact_val,
    },
    "three_letter_budget": {
        "n": ns, "r": rs, "per_letter": per_letter,
        "raw_total": raw_total,
        "reindexed_total": reindexed_total,
        "padded_total": padded_total,
    },
    "real_normalization_toy": {
        "f": f, "m": m, "rank_L": rank_L, "N0": N0,
        "finrank_Zp_O": rho, "residue_length_d": residue_length,
        "length_O_of_O_mod_p": O_quotient_length,
        "Zp_bound": N0 * rho,
        "sample_Zp_length": Zp_length,
        "computed_O_length": str(O_length),
        "O_bound": O_bound,
        "real_normalizer": str(normalizer),
        "normalized_actual": str(O_length * normalizer),
        "normalized_bound": str(O_bound * normalizer),
        "normalized_actual_decimal": float(O_length * normalizer),
        "normalized_bound_decimal": float(O_bound * normalizer),
    },
}
assert not [x for x in multiples if x != 0]
assert R < b and b + W + eta <= (p - 3) * a
assert all(v <= a + 1 for u, v in interval_sums.items() if int(u) in low)
assert all(v == 0 for u, v in interval_sums.items() if int(u) in far_negative)
assert raw_total == reindexed_total <= padded_total
assert O_length <= O_bound
Path(__file__).with_name("toy.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
