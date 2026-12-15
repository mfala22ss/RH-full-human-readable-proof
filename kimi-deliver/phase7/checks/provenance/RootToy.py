from fractions import Fraction
import json

P = 5
q = 25
P_s = 5
alpha = {"Y_i": 1, "Y_s": 1, "X_s": 7}
E = q * alpha["Y_i"] + P_s * alpha["Y_s"]
M = q * P_s * alpha["X_s"]
count = E * q
excess = Fraction(E, q) - Fraction(M, q * q)
Delta_i = Fraction(2, 5)
Delta_s = Fraction(2, 5)
omega = Delta_i / q
finite_exchange_gain = q * P_s * omega
finite_other_loss = Fraction(P_s, 1) * Delta_i / q
result = {
    "label": "arithmetic toy, not a model of TwistingData and not a vacuity proof",
    "P": P,
    "q": q,
    "P_s": P_s,
    "alpha": alpha,
    "E": E,
    "M": M,
    "E_times_q": count,
    "count_against_degree": [count, M],
    "excess_exact": str(excess),
    "excess_decimal": float(excess),
    "omega_exact": str(omega),
    "omega_decimal": float(omega),
    "q_times_P_s_times_omega": float(finite_exchange_gain),
    "P_s_times_Delta_i_over_q": float(finite_other_loss),
    "Delta_s_minus_loss": float(Delta_s - finite_other_loss),
}
assert count <= M
assert excess == Fraction(-1, 5)
assert finite_exchange_gain == 2
assert finite_other_loss == Fraction(2, 25)
assert Delta_s - finite_other_loss == Fraction(8, 25)
print(json.dumps(result, indent=2))
