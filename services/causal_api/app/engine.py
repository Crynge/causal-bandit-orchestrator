from __future__ import annotations

from .data import control_tower_seed, experiment_catalog
from .models import ControlTowerSummary, ExperimentDecision, ExperimentScenario


def doubly_robust_reward(scenario: ExperimentScenario, arm_id: str) -> float:
    arm = next(item for item in scenario.arms if item.arm_id == arm_id)
    direct = arm.outcome_prediction
    correction = (arm.observed_reward - arm.outcome_prediction) / arm.propensity_score
    dr_reward = direct + correction * arm.allocation_pct
    penalty = scenario.overlap_risk * 0.015 + scenario.exposure_pressure * 0.02
    return round(max(0.0, dr_reward - penalty), 4)


def best_arm_decision(scenario: ExperimentScenario) -> ExperimentDecision:
    ranked = sorted(
        ((arm.arm_id, doubly_robust_reward(scenario, arm.arm_id)) for arm in scenario.arms),
        key=lambda item: item[1],
        reverse=True,
    )
    best_arm, best_reward = ranked[0]
    allocation = min(0.65, max(0.34, 0.42 + best_reward))
    if scenario.overlap_risk >= 0.75:
        interference_status = "switchback recommended"
    elif scenario.overlap_risk >= 0.55:
        interference_status = "spillover watch"
    else:
        interference_status = "clean"

    if best_reward >= 0.15:
        sequential_status = "eligible for early stop"
    elif best_reward >= 0.11:
        sequential_status = "continue with guarded acceleration"
    else:
        sequential_status = "hold boundary"

    return ExperimentDecision(
        experiment_id=scenario.experiment_id,
        recommended_arm=best_arm,
        recommended_allocation_pct=round(allocation, 2),
        doubly_robust_reward=best_reward,
        sequential_status=sequential_status,
        interference_status=interference_status,
        explanation=f"{best_arm} leads on adjusted reward after overlap and saturation penalties.",
    )


def generate_control_tower() -> ControlTowerSummary:
    seed = control_tower_seed()
    fresh_decisions = [best_arm_decision(scenario) for scenario in experiment_catalog()]
    return seed.model_copy(update={"decisions": fresh_decisions})

