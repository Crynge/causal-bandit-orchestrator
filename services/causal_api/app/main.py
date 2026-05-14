from __future__ import annotations

from fastapi import FastAPI, HTTPException

from .data import experiment_catalog
from .engine import best_arm_decision, generate_control_tower
from .models import CommandRequest


app = FastAPI(
    title="Causal Bandit Orchestrator",
    version="1.0.0",
    description="Real-time adaptive experimentation control tower with causal bandit orchestration.",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/control-tower")
def control_tower():
    return generate_control_tower()


@app.get("/api/experiments")
def experiments():
    return experiment_catalog()


@app.get("/api/experiments/{experiment_id}")
def experiment_detail(experiment_id: str):
    scenario = next((item for item in experiment_catalog() if item.experiment_id == experiment_id), None)
    if scenario is None:
        raise HTTPException(status_code=404, detail="Experiment not found")
    return {
        "experiment": scenario,
        "decision": best_arm_decision(scenario),
    }


@app.post("/api/command/plan")
def plan_command(payload: CommandRequest):
    prompt = payload.prompt.strip()
    lowered = prompt.lower()

    if "pause" in lowered:
        action = "pause overlapping test"
    elif "increase" in lowered or "shift" in lowered:
        action = "reallocate traffic"
    else:
        action = "monitor and simulate"

    if "geo" in lowered or "region" in lowered:
        scope = "geo-targeted experiment lane"
    elif "retarget" in lowered or "bid" in lowered:
        scope = "media-buying lane"
    else:
        scope = "cross-channel experiment portfolio"

    return {
        "prompt": prompt,
        "parsed": {
            "action": action,
            "scope": scope,
            "confidence": 0.9,
        },
        "policyChecks": [
            "no arm above 65% allocation",
            "holdout remains above 10%",
            "interference watchlist re-evaluated before execution",
        ],
    }

