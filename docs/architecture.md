# Architecture

## System view

```mermaid
flowchart LR
  A["User events / microservices"] --> B["Java telemetry stream processor"]
  B --> C["Go gateway"]
  C --> D["Python causal API"]
  D --> E["Rust bandit core"]
  D --> F["Sequential testing module"]
  D --> G["Interference GP bridge"]
  D --> H["Postgres / Timescale / warehouse views"]
  D --> I["Next.js control tower"]
  J["Offline validator (Scala)"] --> D
```

## Design goals

- high-rate assignment with a low-latency scoring path
- interference-aware prioritization
- executive-readable decision traces
- room for multi-region federation and replay

## Runnable core in this repo

The functional release in this repository centers on:

- a Python causal API for control-tower summaries and experiment decisioning
- a high-end Next.js dashboard for monitoring
- replayable tests and smoke checks

## Polyglot extension surfaces

- Rust: bandit scoring and arm selection kernel
- Go: API gateway and edge-safe service surface
- Java: stream enrichment
- Scala: offline backtests and replay
- Julia: interference modeling bridge
- SQL: storage and derived lift views

