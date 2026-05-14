import { state } from "../lib/demo";

export function ControlTower() {
  return (
    <div className="shell">
      <section className="hero">
        <div>
          <div className="eyebrow">Adaptive experimentation control tower</div>
          <h1 className="heroTitle">Causal Bandit Orchestrator</h1>
          <p className="heroCopy">
            A precision dashboard for concurrent experimentation, doubly robust traffic movement,
            interference-aware decisions, and sequential stopping. It is built to show what is safe
            to scale now, what should be held out, and where overlapping tests are stealing clarity.
          </p>

          <div className="heroActions">
            <div className="pill">
              <strong>Daily profit uplift</strong>
              <span className="pillValue">${state.dailyProfitUplift.toLocaleString()}</span>
            </div>
            <div className="pill">
              <strong>Expected lift</strong>
              <span className="pillValue">{state.expectedLift}</span>
            </div>
            <div className="pill">
              <strong>Regret reduction</strong>
              <span className="pillValue">{state.regretReduction}</span>
            </div>
          </div>
        </div>

        <div className="heroSide">
          <div className="heroPanel">
            <div className="signalLabel">Portfolio drift score</div>
            <div className="heroPanelValue">{state.driftScore}</div>
            <p className="finePrint">
              Lower is better. This number compresses assignment instability, reward noise, and overlap stress.
            </p>
          </div>

          <div className="heroPanel">
            <div className="signalLabel">Natural-language command</div>
            <p className="finePrint" style={{ marginTop: 10 }}>{state.command.prompt}</p>
            <p className="finePrint">
              Parsed as <strong>{state.command.parsed.action}</strong> across the{" "}
              <strong>{state.command.parsed.scope}</strong> with confidence{" "}
              <strong>{state.command.parsed.confidence}</strong>.
            </p>
          </div>
        </div>
      </section>

      <section className="signalGrid section">
        {state.signalCards.map((card) => (
          <div className="signal" key={card.label}>
            <div className="signalLabel">{card.label}</div>
            <span className="signalValue">{card.value}</span>
            <div className="finePrint">{card.note}</div>
          </div>
        ))}
      </section>

      <section className="metricGrid section">
        {state.metrics.map((card) => (
          <div className="metric" key={card.label}>
            <div className="metricLabel">{card.label}</div>
            <span className="metricValue">{card.value}</span>
            <div className="finePrint">{card.note}</div>
          </div>
        ))}
      </section>

      <section className="grid section sectionTwo">
        <div className="tableCard">
          <h2 className="sectionTitle">Experiment roster</h2>
          <p className="sectionCopy">
            Active experiments tracked with overlap risk, best current arm, and interference status.
          </p>
          <table>
            <thead>
              <tr>
                <th>Experiment</th>
                <th>Domain</th>
                <th>Overlap</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {state.experiments.map((item) => (
                <tr key={item.id}>
                  <td>{item.id}</td>
                  <td>{item.domain}</td>
                  <td>{(item.overlap * 100).toFixed(0)}%</td>
                  <td>
                    <span className={`tag ${item.status === "clean" ? "tagGood" : item.status === "spillover watch" ? "tagWatch" : "tagRisk"}`}>
                      {item.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div className="decisionCard">
          <h2 className="sectionTitle">Decision lane</h2>
          <p className="sectionCopy">
            Top recommended actions from the current doubly robust allocation pass.
          </p>
          <div className="decisionGrid">
            {state.decisions.map((decision) => (
              <div className="decisionRow" key={decision.title}>
                <strong>{decision.title}</strong>
                <div>{decision.reward}</div>
                <div className="finePrint">{decision.note}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="grid section sectionTwo">
        <div className="timelineCard">
          <h2 className="sectionTitle">Decision trace</h2>
          <p className="sectionCopy">
            Replayable operational events from the current orchestration cycle.
          </p>
          <div className="timeline">
            {state.timeline.map((entry) => (
              <div className="timelineEntry" key={entry.when + entry.title}>
                <div className="timelineMeta">{entry.when} · {entry.source}</div>
                <strong>{entry.title}</strong>
                <div className="finePrint">{entry.note}</div>
              </div>
            ))}
          </div>
        </div>

        <div className="card">
          <h2 className="sectionTitle">Policy and agent mesh</h2>
          <p className="sectionCopy">
            Guardrails and specialist agents that keep adaptive experimentation credible under pressure.
          </p>
          <div className="policyStack">
            {state.policy.map((entry) => (
              <div className="policyEntry" key={entry.title}>
                <strong>{entry.title}</strong>
                <div className="finePrint">{entry.note}</div>
              </div>
            ))}
          </div>
          <div className="meshStack" style={{ marginTop: 16 }}>
            {state.mesh.map((entry) => (
              <div className="meshEntry" key={entry.title}>
                <strong>{entry.title}</strong>
                <div className="finePrint">{entry.note}</div>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}

