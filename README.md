# Causal Bandit Orchestrator

Adaptive experimentation platform for **real-time causal testing**, **doubly robust bandit allocation**, **interference detection**, **sequential stopping**, and **federated experiment coordination**.

This repository is designed for teams that run many experiments at once and need a single system that can answer:

- which experiment gets more traffic right now
- whether overlapping tests are contaminating each other
- when a test can stop early without statistical shortcuts
- how much incremental business lift each experiment actually creates

## Screenshot

![Causal Bandit Orchestrator control tower](docs/screenshots/control-tower.png)

## Why this repo exists

Typical experimentation stacks optimize one test at a time. Real growth systems do not behave that way. They run:

- multiple concurrent channel tests
- geo and audience experiments that interfere with one another
- delayed rewards like conversion or subscription
- conflicting optimization goals like lift, margin, and saturation control

`causal-bandit-orchestrator` is a production-shaped blueprint for that harder reality.

## Core capabilities

- **Hierarchical experiment registry**
  - track active experiments, arms, exposure policies, and causal graph context
- **Doubly robust bandit engine**
  - combines outcome and propensity adjustment to reduce bias under imperfect assignment
- **Sequential testing control tower**
  - alpha-spending and e-value style stopping signals with marketer-readable boundaries
- **Interference detection**
  - flags experiments with geographic, temporal, or audience spillover risk
- **Policy-constrained traffic movement**
  - prevents oversaturation, keeps holdouts alive, and respects business rules
- **Executive dashboard**
  - incremental lift, regret pressure, spillover health, and active decision trace

## Monorepo structure

```text
causal-bandit-orchestrator/
├── bandit-core/            # Rust - assignment and allocation engine surface
├── causal-estimators/      # Python - causal and doubly robust helpers
├── sequential-testing/     # Python - alpha spending and stopping boundaries
├── interference-gp/        # Julia/Python bridge for spillover modeling
├── api-gateway/            # Go - control plane gateway starter
├── services/causal_api/    # FastAPI runnable demo API
├── stream-processor/       # Java - telemetry enrichment starter
├── frontend-dashboard/     # Next.js precision control-tower dashboard
├── offline-validator/      # Scala - historical replay starter
├── kubernetes/             # Helm and deployment placeholders
├── tests/                  # unit + smoke tests
└── docs/                   # architecture, audit, notes
```

## Quick start

### API

```powershell
python -m pip install -r services\causal_api\requirements.txt
uvicorn services.causal_api.app.main:app --reload --port 8021
```

### Dashboard

```powershell
cd frontend-dashboard
npm install
npm run dev
```

### Full audit

```powershell
cd C:\Users\samee\Documents\Codex\2026-04-23-please-create-a-github-repo-to\causal-bandit-orchestrator
npm run audit
python tests\api_smoke.py
```

## Main endpoints

- `GET /health`
- `GET /api/control-tower`
- `GET /api/experiments`
- `GET /api/experiments/{experiment_id}`
- `POST /api/command/plan`

## Verification

The latest validation results are recorded in [docs/final-audit.md](docs/final-audit.md).

## Maintainer

Built and maintained by **Sameer Alam**. See [AUTHORS.md](AUTHORS.md).

