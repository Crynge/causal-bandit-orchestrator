from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class ExperimentArm(BaseModel):
    arm_id: str
    label: str
    allocation_pct: float = Field(ge=0.0, le=1.0)
    observed_reward: float
    propensity_score: float = Field(ge=0.01, le=1.0)
    outcome_prediction: float
    outcome_count: int = Field(ge=0)


class ExperimentScenario(BaseModel):
    experiment_id: str
    title: str
    domain: str
    stage: str
    overlap_risk: float = Field(ge=0.0, le=1.0)
    exposure_pressure: float = Field(ge=0.0, le=1.0)
    carryover_days: int = Field(ge=0)
    confidence: float = Field(ge=0.0, le=1.0)
    arms: list[ExperimentArm]


class ExperimentDecision(BaseModel):
    experiment_id: str
    recommended_arm: str
    recommended_allocation_pct: float
    doubly_robust_reward: float
    sequential_status: str
    interference_status: str
    explanation: str


class ControlTowerSummary(BaseModel):
    generated_at: str
    active_experiments: int
    guarded_experiments: int
    expected_incremental_lift_pct: float
    expected_regret_reduction_pct: float
    experiments: list[ExperimentScenario]
    decisions: list[ExperimentDecision]
    warnings: list[str]
    metrics: dict[str, Any]


class CommandRequest(BaseModel):
    prompt: str

