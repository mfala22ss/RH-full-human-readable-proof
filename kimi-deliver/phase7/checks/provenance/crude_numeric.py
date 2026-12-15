import json
import math
from fractions import Fraction as F

L = 2.0
u = 2.0
v = 3.0
H = (L ** L) ** 3
K = H * math.exp(v + u + u / 2)
W = K ** 2
d, c0, cv, beta, t, N, eta, P = map(F, (2, 3, 5, 2, F(1, 2), 7, 4, 11))
adot = d * beta * P / cv
delta_left = (cv / c0) * (t * c0 * eta * N / d) * adot
delta_right = eta * ((beta / beta) * (N * P))
out = {
    "label": "TOY, scalar real-number model only, not admissible Data",
    "delta_toy": {
        "d": str(d), "c1": str(c0), "c_vartheta": str(cv),
        "beta": str(beta), "t": str(t), "N": str(N), "eta_or_hook": str(eta), "P": str(P),
        "unscaled_A_pair": str(adot),
        "left_rescaled_A_pair": str(delta_left),
        "right_eta_times_beta_ratio_times_NP": str(delta_right),
    },
    "L": L,
    "u_x99_b2": u,
    "v_x200_b2": v,
    "hook_bound_H_eq_L_pow_L_cubed": H,
    "K": K,
    "W_eq_K_squared": W,
    "K_times_sqrt_W": K * math.sqrt(W),
    "difference_K_sqrt_W_minus_W": K * math.sqrt(W) - W,
    "log_K": math.log(K),
    "log_W": math.log(W),
    "log_W_formula_eq_12_log_2_plus_12": 12 * math.log(2) + 12,
    "exp_22": math.exp(22),
    "exp_24": math.exp(24),
    "W_le_exp_22": W <= math.exp(22),
    "W_le_exp_24": W <= math.exp(24),
    "compiled_lean_bound_uses_exp_24": True,
}
with open("crude_numeric.json", "w") as f:
    json.dump(out, f, indent=2)
    f.write("\n")
print(json.dumps(out, indent=2))
assert delta_left == delta_right == 308
assert H == 64
assert math.isclose(v + u + u / 2, 6)
assert math.isclose(K * math.sqrt(W), W, rel_tol=1e-14)
assert math.isclose(math.log(W), 12 * math.log(2) + 12, rel_tol=1e-14)
assert W <= math.exp(22)
