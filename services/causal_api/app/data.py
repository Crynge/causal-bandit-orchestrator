from __future__ import annotations

from datetime import datetime, timezone

from .models import ControlTowerSummary, ExperimentArm, ExperimentDecision, ExperimentScenario


def experiment_catalog() -> list[ExperimentScenario]:
    return [
        ExperimentScenario(
            experiment_id="exp-geo-promo-014",
            title="Geo discount saturation control",
            domain="paid-social",
            stage="running",
            overlap_risk=0.71,
            exposure_pressure=0.67,
            carryover_days=6,
            confidence=0.83,
            arms=[
                ExperimentArm(
                    arm_id="arm-a",
                    label="12% discount",
                    allocation_pct=0.28,
                    observed_reward=0.094,
                    propensity_score=0.33,
                    outcome_prediction=0.082,
                    outcome_count=1387,
                ),
                ExperimentArm(
                    arm_id="arm-b",
                    label="Bundle value message",
                    allocation_pct=0.49,
                    observed_reward=0.121,
                    propensity_score=0.37,
                    outcome_prediction=0.109,
                    outcome_count=1512,
                ),
                ExperimentArm(
                    arm_id="arm-c",
                    label="Hold margin line",
                    allocation_pct=0.23,
                    observed_reward=0.061,
                    propensity_score=0.30,
                    outcome_prediction=0.064,
                    outcome_count=1026,
                ),
            ],
        ),
        ExperimentScenario(
            experiment_id="exp-ltv-upsell-022",
            title="On-site upsell sequencing",
            domain="product-growth",
            stage="running",
            overlap_risk=0.36,
            exposure_pressure=0.42,
            carryover_days=3,
            confidence=0.88,
            arms=[
                ExperimentArm(
                    arm_id="arm-a",
                    label="Immediate bundle upsell",
                    allocation_pct=0.31,
                    observed_reward=0.113,
                    propensity_score=0.31,
                    outcome_prediction=0.101,
                    outcome_count=1711,
                ),
                ExperimentArm(
                    arm_id="arm-b",
                    label="Post-checkout follow-up",
                    allocation_pct=0.46,
                    observed_reward=0.146,
                    propensity_score=0.39,
                    outcome_prediction=0.132,
                    outcome_count=1884,
                ),
                ExperimentArm(
                    arm_id="arm-c",
                    label="Education-first path",
                    allocation_pct=0.23,
                    observed_reward=0.092,
                    propensity_score=0.30,
                    outcome_prediction=0.090,
                    outcome_count=1091,
                ),
            ],
        ),
        ExperimentScenario(
            experiment_id="exp-retarget-bid-031",
            title="Retargeting bid ladder",
            domain="media-buying",
            stage="guarded",
            overlap_risk=0.82,
            exposure_pressure=0.74,
            carryover_days=8,
            confidence=0.71,
            arms=[
                ExperimentArm(
                    arm_id="arm-a",
                    label="Aggressive bid climb",
                    allocation_pct=0.22,
                    observed_reward=0.082,
                    propensity_score=0.29,
                    outcome_prediction=0.079,
                    outcome_count=1118,
                ),
                ExperimentArm(
                    arm_id="arm-b",
                    label="Steady bid with margin cap",
                    allocation_pct=0.55,
                    observed_reward=0.115,
                    propensity_score=0.41,
                    outcome_prediction=0.110,
                    outcome_count=1940,
                ),
                ExperimentArm(
                    arm_id="arm-c",
                    label="Geo-aware throttling",
                    allocation_pct=0.23,
                    observed_reward=0.104,
                    propensity_score=0.30,
                    outcome_prediction=0.098,
                    outcome_count=1011,
                ),
            ],
        ),
    ]


def seeded_decisions() -> list[ExperimentDecision]:
    return [
        ExperimentDecision(
            experiment_id="exp-geo-promo-014",
            recommended_arm="arm-b",
            recommended_allocation_pct=0.58,
            doubly_robust_reward=0.137,
            sequential_status="continue with guarded acceleration",
            interference_status="geo spillover watch",
            explanation="Bundle value messaging dominates on DR reward while keeping saturation lower than raw discount pressure.",
        ),
        ExperimentDecision(
            experiment_id="exp-ltv-upsell-022",
            recommended_arm="arm-b",
            recommended_allocation_pct=0.61,
            doubly_robust_reward=0.161,
            sequential_status="eligible for early stop within 6 hours",
            interference_status="clean",
            explanation="Post-checkout follow-up is winning both on profit-adjusted reward and regret containment.",
        ),
        ExperimentDecision(
            experiment_id="exp-retarget-bid-031",
            recommended_arm="arm-b",
            recommended_allocation_pct=0.52,
            doubly_robust_reward=0.119,
            sequential_status="hold boundary",
            interference_status="switchback recommended",
            explanation="The stable bid ladder is the safest arm while the system bounds spillover before scaling further.",
        ),
    ]


def control_tower_seed() -> ControlTowerSummary:
    return ControlTowerSummary(
        generated_at=datetime.now(timezone.utc).isoformat(),
        active_experiments=3,
        guarded_experiments=2,
        expected_incremental_lift_pct=11.8,
        expected_regret_reduction_pct=17.6,
        experiments=experiment_catalog(),
        decisions=seeded_decisions(),
        warnings=[
            "Geo discount and retargeting experiments are sharing users in two metro clusters.",
            "Retargeting bid ladder is close to the exposure ceiling for northeast audiences.",
        ],
        metrics={
            "experiments_this_hour": 41,
            "drift_score": 0.18,
            "interference_alerts": 2,
            "expected_daily_profit_uplift": 28410,
        },
    )

