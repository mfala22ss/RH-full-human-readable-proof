import json
from fractions import Fraction
from pathlib import Path

p, J, W, V, eta, G, b, X = 7, 2, 80, 2, 10, 8, 50000, 2560
ke, d = 1, 0

def nat_log(base, n):
    value = 0
    power = 1
    while power * base <= n:
        power *= base
        value += 1
    return value

L = nat_log(p, 2 * b)
A = (J + 1) * X
kappa = 12 * A + 1
E = 10**4 * X * (J + 1)
geometric_terms = [p**a for a in range(J + 1)]
S = sum(geometric_terms)
s0 = 3 * b // 5
inner_G = 2 * W
inner_n = 2 * W

T = lambda a: a in (0, 1)
beta = lambda a: b if T(a) else G
epsilon = lambda a: -1 if a == 0 else 1
C = lambda a: all(not T(a - n) for n in range(1, J + 1))
assert C(4)
assert [C(a) for a in range(1, 5)] == [False, False, False, True]

# The only two thick terms with gaps between one and J are at offsets 1 and 0.
# The no-three premise is nonempty only for base 1, gap 1, and then offset 0.
no_third_instances = []
for i in range(-20, 21):
    for s in range(1, J + 1):
        if T(i) and T(i - s):
            for t in range(1, J + 1):
                assert not T(i - (s + t))
                no_third_instances.append({"base": i, "s": s, "t": t,
                                           "second": i - s, "third": i - (s + t)})

nearest_l, distinguished_t = 4, 1
assert distinguished_t + J + 1 == nearest_l
assert T(0)  # the current letter at offset zero is thick
assert T(distinguished_t)  # stepBack one is the distinguished thick letter

# With the current letter at offset zero, stepBack a has offset a.
Tb = T
betab = beta
epsb = epsilon
assert [a for a in range(0, 5) if Tb(a)] == [0, 1]
assert epsb(1) != epsb(0)
index_rows = []
for a in range(nearest_l):
    if a == distinguished_t:
        continue
    sign_or_thin = epsb(a) != epsb(distinguished_t) or betab(a) + V <= eta
    trailing = (not distinguished_t < a) or betab(a) + W <= inner_G
    assert sign_or_thin and trailing
    index_rows.append({"a": a, "thick": Tb(a), "beta": betab(a),
                       "epsilon": epsb(a), "sign_or_thin": sign_or_thin,
                       "trailing_window": trailing})

real_upper = Fraction(3, 5) * b + Fraction(4, 11) * b
result = {
    "label": "TOY: numerical scale and backward-index model, not a pairing witness",
    "parameters": {"p": p, "J": J, "W": W, "V": V, "eta": eta, "G": G,
                   "b": b, "X": X, "chart_e": ke, "differentExp": d, "nat_log_p_2b": L},
    "hypothesis_computations": {
        "V_plus_4eta": [V + 4 * eta, W],
        "G_plus_V": [G + V, eta],
        "11_times_pJ_plus_1_times_W": [11 * (p**J + 1) * W, b],
        "four_times_window_sum_times_W": [4 * (J + 1 + d + L) * W, X],
        "h_delta": [ke * (2 * b), p**(J + 1) * X],
        "h_eight": [8 * ke, p**(J + 1)]
    },
    "cut_window_specialization": {
        "inner_n": inner_n, "inner_G": inner_G, "kappa": kappa,
        "E": E, "51_kappa": 51 * kappa,
        "51_kappa_le_E": 51 * kappa <= E,
        "size_left": (J + 1 + d + L) * inner_n + d * inner_G,
        "size_right": X,
        "depth_bound": [W, p * inner_n]
    },
    "geometric": {"terms": geometric_terms, "S": S, "S_lt_2_pJ": S < 2 * p**J,
                  "s0": s0, "2W_S": inner_G * S,
                  "actual_thick_cost": s0 + inner_G * S,
                  "actual_thick_cost_lt_b": s0 + inner_G * S < b,
                  "real_upper_exact": str(real_upper),
                  "real_upper_approx": float(real_upper),
                  "real_upper_lt_b": real_upper < b},
    "index_toy": {
        "thick_offsets_on_integer_line": [0, 1], "all_other_integer_offsets_thin": True,
        "C_at_positive_offsets_1_to_4": [C(a) for a in range(1, 5)],
        "nearest_cut_l": nearest_l, "distinguished_t": distinguished_t,
        "no_third_instances": no_third_instances,
        "backward_rows_excluding_t": index_rows
    }
}
Path("checks/numerical.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
