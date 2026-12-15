from fractions import Fraction
from math import gcd, isqrt
import json

rho_re = Fraction(4, 5)
epsilon = (min(rho_re, Fraction(1)) - Fraction(1, 2)) / 51
beta = 8 * epsilon + Fraction(1, 2)

q = 1
N0 = 18480 * q
a = 9240 * q - 1
d = 9239
is_prime_by_trial_division = d > 1 and all(d % n != 0 for n in range(2, isqrt(d) + 1))

result = {
    "scope": "Explicitly toy finite calculations, not analytic evidence or a compact replay",
    "rho_re": str(rho_re),
    "epsilon": str(epsilon),
    "beta": str(beta),
    "rho_re_with_common_denominator": str(Fraction(136, 170)),
    "epsilon_checks": {
        "epsilon_over_six_positive": epsilon / 6 > 0,
        "epsilon_less_than_one_hundredth": epsilon < Fraction(1, 100),
        "beta_greater_than_half": beta > Fraction(1, 2),
        "beta_less_than_rho_re": beta < rho_re,
    },
    "class_q_1": {
        "q": q,
        "N0": N0,
        "a": a,
        "a_squared": a * a,
        "N0_times_4619_plus_1": N0 * 4619 + 1,
        "a_squared_mod_N0": (a * a) % N0,
        "d": d,
        "d_prime_by_trial_division": is_prime_by_trial_division,
        "d_mod_N0_equals_a": d % N0 == a % N0,
        "N0_divides_twice_d_plus_1": (2 * (d + 1)) % N0 == 0,
        "N0_does_not_divide_d_plus_1": (d + 1) % N0 != 0,
        "d_mod_8": d % 8,
        "gcd_N0_d": gcd(N0, d),
        "N1_at_zero": N0 * 243,
        "gcd_N1_at_zero_d": gcd(N0 * 243, d),
    },
}
assert result["epsilon_checks"] == {
    "epsilon_over_six_positive": True,
    "epsilon_less_than_one_hundredth": True,
    "beta_greater_than_half": True,
    "beta_less_than_rho_re": True,
}
assert epsilon == Fraction(1, 170)
assert beta == Fraction(93, 170)
assert rho_re == Fraction(136, 170)
assert a * a == N0 * 4619 + 1 == 85359121
assert all(result["class_q_1"][key] for key in [
    "d_prime_by_trial_division", "d_mod_N0_equals_a",
    "N0_divides_twice_d_plus_1", "N0_does_not_divide_d_plus_1",
])
assert result["class_q_1"]["d_mod_8"] == 7
assert result["class_q_1"]["gcd_N0_d"] == 1
assert result["class_q_1"]["gcd_N1_at_zero_d"] == 1

with open("checks/numerical.json", "w") as f:
    json.dump(result, f, indent=2)
    f.write("\n")
print(json.dumps(result, indent=2))
