from decimal import Decimal, getcontext
import math, json
getcontext().prec = 50
assert math.log(101) * 100 < 462
left = math.log(3840) + 2000 * (6 * 0.005 - 0.5)
right = 2000 * (8 * 0.005 - 0.5)
assert left < right
log_two_first_minus_target = math.log(2 * 3840) + 2000 * ((6 * 0.005 - 0.5) - (8 * 0.005 - 0.5))
assert log_two_first_minus_target < 0
data = {
    'spine_data': {
        'a': 0.0008, 'y': 250000, 'ay': 200,
        'W': math.exp(200),
        'h3': 1e12 * 250000 ** 2,
        'hL': (8019 + 2) * 10368 ** 7 * 250000 ** 8,
        'hC': 8019 * 2 ** 7 * 7 * 250000,
        'density_first_comparison': {'A': 1, 'n': 2, 'H': 2, 'W': 100, 'Z': 20, 'card': 1,
            'q': 0.5, 'An2nWH2': 3200, 'qAn2nWH2': 1600, 'cardW4': 100000000, 'cardW6': 1000000000000,
            'verified': 20 <= 1600 <= 100000000 <= 1000000000000},
        'source_review_erratum': 'ay is 200, not 16; the density comparison starts at 20 <= 1600, not an equality of tower degree with card*W^4'
    },
    'spine_B': {'cardinality_budget_value': 100 * math.log(101), 'log101_decimal_is_approximation': True},
    'spine_one_sided': {
        'epsilon': 0.005,
        'logx': 2000,
        'phi_N0_toy': 3840,
        'log_phi_plus_6epsilon_minus_half_times_logx': left,
        'target_log': right,
        't0': 10**6 * 2000,
        'twice_first_term_strictly_below_target': log_two_first_minus_target < 0,
        'log_two_first_terms_minus_target_log': log_two_first_minus_target,
        'direct_float_comparison_rejected_because_double_exponentials_underflow': True,
        'scope': 'scale calculation only, not admissible-data or RH verification'
    }
}
print(json.dumps(data, indent=2))
