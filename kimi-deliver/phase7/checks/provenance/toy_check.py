import json
import math

h = 2.0
A_star = 1.0
gamma_one = 2.0
gamma_twist = 4.0
lift_one = 4.0
lift_twist = 4.0 * math.sqrt(2.0)
gl_one = 0.5
gl_twist = 1.0 / math.sqrt(2.0)

nu_one = abs(lift_one) ** 2
nu_twist = abs(lift_twist) ** 2
Delta_one = h * abs(gl_one) ** 2
Delta_twist = h * abs(gl_twist) ** 2
V_one = nu_one * Delta_one
V_twist = nu_twist * Delta_twist
R_one = h * abs(gamma_one * A_star) ** 2
R_twist = h * abs(gamma_twist * A_star) ** 2
Gamma_ratio = abs(gamma_twist / gamma_one) ** 2
left_ratio = nu_one / nu_twist
right_ratio = (Delta_twist / Delta_one) / Gamma_ratio

assert math.isclose(V_one, R_one)
assert math.isclose(V_twist, R_twist)
assert math.isclose(left_ratio, right_ratio)
assert math.isclose(lift_one * gl_one, gamma_one * A_star)
assert math.isclose(lift_twist * gl_twist, gamma_twist * A_star)

# Toy scale constants only. These are not admissible Data and not an existence witness.
d = 1.0
r = 10.0
m = 1.0
k = r + 1.0 - m
B0 = 1.0
x999 = 0.1
logB = 12.0
U = 2.0
arch_alpha = d * (2.0 * r * B0)
padic_e_at_2 = d * r * 1.0
common_height = arch_alpha + padic_e_at_2
hecke_height = 10.0 * m * x999 + k * (6.0 * B0 - U)
combined_height = common_height + hecke_height
target_height = d * k * (logB * B0 - U)
scale_left = 3.0 * r * B0 + 10.0 * m * x999 + 6.0 * k * B0
scale_right = k * logB * B0
assert k == 10.0
assert common_height == 30.0
assert combined_height <= target_height
assert scale_left <= scale_right
assert Delta_one <= math.exp(2.0 * B0)
assert Delta_twist <= math.exp(B0)

result = {
    "label": "toy only, not admissible data or a nonvacuity witness",
    "scalar_model": {
        "h": h,
        "A_star": A_star,
        "gamma_one": gamma_one,
        "gamma_twist": gamma_twist,
        "lift_one": lift_one,
        "lift_twist": lift_twist,
        "gl_one": gl_one,
        "gl_twist": gl_twist,
        "nu_one": nu_one,
        "nu_twist": nu_twist,
        "Delta_one": Delta_one,
        "Delta_twist": Delta_twist,
        "V_one": V_one,
        "R_one": R_one,
        "V_twist": V_twist,
        "R_twist": R_twist,
        "Gamma_ratio": Gamma_ratio,
        "volume_ratio": left_ratio,
        "determinant_times_inverse_Hecke_ratio": right_ratio
    },
    "budget_model": {
        "d": d,
        "r": r,
        "m": m,
        "k": k,
        "B0": B0,
        "x999": x999,
        "logB": logB,
        "U": U,
        "arch_alpha": arch_alpha,
        "padic_e_at_2": padic_e_at_2,
        "common_height": common_height,
        "hecke_height": hecke_height,
        "combined_height": combined_height,
        "target_height": target_height,
        "scale_left": scale_left,
        "scale_right": scale_right,
        "exp_20": math.exp(20.0),
        "exp_10": math.exp(10.0),
        "exp_2": math.exp(2.0),
        "exp_1": math.exp(1.0)
    }
}
print(json.dumps(result, indent=2, sort_keys=True))
