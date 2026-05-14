def interference_watch_score(overlap_risk: float, carryover_days: int) -> float:
    return round(overlap_risk * 0.7 + min(carryover_days / 14, 1) * 0.3, 4)

