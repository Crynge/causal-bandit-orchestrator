def doubly_robust_update(outcome_prediction: float, observed_reward: float, propensity: float) -> float:
    correction = (observed_reward - outcome_prediction) / max(propensity, 0.01)
    return outcome_prediction + correction

