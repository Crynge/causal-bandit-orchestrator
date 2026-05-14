from services.causal_api.app.data import experiment_catalog
from services.causal_api.app.engine import best_arm_decision, doubly_robust_reward, generate_control_tower


def test_doubly_robust_reward_is_non_negative():
    scenario = experiment_catalog()[0]
    reward = doubly_robust_reward(scenario, scenario.arms[0].arm_id)
    assert reward >= 0


def test_best_arm_decision_returns_existing_arm():
    scenario = experiment_catalog()[1]
    decision = best_arm_decision(scenario)
    assert decision.recommended_arm in {arm.arm_id for arm in scenario.arms}
    assert 0 <= decision.recommended_allocation_pct <= 1


def test_control_tower_contains_decisions():
    summary = generate_control_tower()
    assert summary.active_experiments >= 1
    assert len(summary.decisions) == len(summary.experiments)

