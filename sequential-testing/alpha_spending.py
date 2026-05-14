def linear_alpha_spending(alpha: float, fraction: float) -> float:
    return round(alpha * min(max(fraction, 0.0), 1.0), 6)

