import json
import math

# Purely numerical toy. It does not construct polar functions or prove the window theorem.
t = 400.0
R = 39.0 / 10.0
k = (400 * 400 + 8) // 9
L = math.log(3.0)
delta = math.log(R) - L
log_ratios = {
    "first_auxiliary_over_one_third_negative": 8.0 * t + L - (k + 1.0) * delta,
    "second_auxiliary_over_one_third_negative": 3.0 * t - t * t + (k + 2.0) * L,
    "moment_envelope_over_one_third_negative": 3.0 * t + 2.0 * L - k * delta,
}
result = {
    "label": "toy only, not a witness for IsPolar or the theorem",
    "t": t,
    "R": R,
    "k": k,
    "t_squared_over_9": t * t / 9.0,
    "log_3": L,
    "delta_log_R_minus_log_3": delta,
    "t_times_delta": t * delta,
    "threshold_99_over_delta": 99.0 / delta,
    "ceiling_lower_and_upper": [t * t / 9.0 - 1.0, float(k), t * t / 9.0 + 1.0],
    "log_ratios": log_ratios,
    "all_log_ratios_negative": all(x < 0.0 for x in log_ratios.values()),
    "small_real_power_toy": {
        "factorial_2_over_4_cubed": math.factorial(2) / 4.0 ** 3,
        "negative_reference_at_t_2_k_2": (2.0 / 27.0) * math.exp(-2.0),
        "signed_envelope_before_K_at_t_2_X_1_R_4_k_2": 2.0 * (2.0 + 2.0) / 4.0 ** 2,
        "moment_envelope_after_K_at_t_2_R_4_k_2": math.exp(4.0) / 8.0,
        "low_tail_exponents_H_and_first_at_t_9_R_7_over_2_v_1": [16.0, 59.5],
        "high_tail_exponents_H_and_second_at_t_9_v_100": [-182.0, -163.0],
    },
}
print(json.dumps(result, indent=2, sort_keys=True))
assert k == 17778
assert t >= 9.0 and 3.0 < R < 4.0
assert t * delta >= 99.0
assert t * t / 9.0 - 1.0 <= k <= t * t / 9.0 + 1.0
assert result["all_log_ratios_negative"]
