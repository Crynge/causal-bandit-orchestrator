export const state = {
  generatedAt: "2026-05-14T17:10:00Z",
  activeExperiments: 41,
  guardedExperiments: 9,
  dailyProfitUplift: 28410,
  regretReduction: "17.6%",
  expectedLift: "11.8%",
  driftScore: "0.18",
  signalCards: [
    {
      label: "Interference watch score",
      value: "0.72",
      note: "Two metros show spillover risk above the switchback threshold."
    },
    {
      label: "Early-stop candidates",
      value: "6",
      note: "Sequential engine has six experiments approaching conclusive boundaries."
    },
    {
      label: "Assignment latency",
      value: "14ms",
      note: "Current target under the low-latency routing budget."
    }
  ],
  metrics: [
    {
      label: "Active experiments",
      value: "41",
      note: "Concurrent experiments flowing through the orchestrator."
    },
    {
      label: "Guarded experiments",
      value: "9",
      note: "Tests under saturation, overlap, or policy watch."
    },
    {
      label: "Expected lift",
      value: "11.8%",
      note: "Portfolio-wide incremental gain estimate."
    },
    {
      label: "Expected daily profit",
      value: "$28.4K",
      note: "Projected profit uplift under current allocation policy."
    }
  ],
  experiments: [
    {
      id: "exp-geo-promo-014",
      domain: "paid-social",
      overlap: 0.71,
      status: "spillover watch",
      bestArm: "Bundle value message"
    },
    {
      id: "exp-ltv-upsell-022",
      domain: "product-growth",
      overlap: 0.36,
      status: "clean",
      bestArm: "Post-checkout follow-up"
    },
    {
      id: "exp-retarget-bid-031",
      domain: "media-buying",
      overlap: 0.82,
      status: "switchback recommended",
      bestArm: "Steady bid with margin cap"
    }
  ],
  decisions: [
    {
      title: "Geo discount saturation control",
      reward: "0.137 DR reward",
      note: "Bundle value messaging leads after overlap and saturation penalties."
    },
    {
      title: "On-site upsell sequencing",
      reward: "0.161 DR reward",
      note: "Post-checkout follow-up is eligible for early stop within six hours."
    },
    {
      title: "Retargeting bid ladder",
      reward: "0.119 DR reward",
      note: "Stable bid ladder remains safest while spillover bounds stay active."
    }
  ],
  timeline: [
    {
      when: "10:02 UTC",
      source: "assignment service",
      title: "Switchback recommendation triggered",
      note: "The system detected northeast geo spillover exceeding the watch threshold."
    },
    {
      when: "10:17 UTC",
      source: "sequential engine",
      title: "Early-stop boundary tightened",
      note: "Upsell sequencing experiment moved into guarded acceleration mode."
    },
    {
      when: "10:40 UTC",
      source: "causal replay",
      title: "Holdout integrity preserved",
      note: "Policy engine rejected an over-allocation request that would have reduced holdout below 10%."
    }
  ],
  policy: [
    {
      title: "Traffic ceiling",
      note: "No single arm may exceed 65% allocation without a fresh policy approval event."
    },
    {
      title: "Holdout floor",
      note: "Control traffic must remain above 10% for any experiment marked as growth-critical."
    }
  ],
  mesh: [
    {
      title: "Doubly Robust Router",
      note: "Combines propensity and outcome views to produce arm scores that are harder to bias."
    },
    {
      title: "Interference Sentinel",
      note: "Tracks spatial and temporal overlap to decide when cluster-randomized fallback is safer."
    },
    {
      title: "Sequential Boundary Keeper",
      note: "Turns continuous monitoring into operational stop or continue recommendations."
    }
  ],
  command: {
    prompt: "shift more traffic to the ltv upsell winner but keep holdout alive and protect northeast retargeting users",
    parsed: {
      action: "reallocate traffic",
      scope: "cross-channel experiment portfolio",
      confidence: 0.9
    }
  }
};

