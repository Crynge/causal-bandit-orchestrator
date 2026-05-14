CREATE TABLE IF NOT EXISTS experiment_assignments (
  assignment_id BIGSERIAL PRIMARY KEY,
  experiment_id TEXT NOT NULL,
  user_key TEXT NOT NULL,
  arm_id TEXT NOT NULL,
  assigned_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  reward_value DOUBLE PRECISION,
  metadata JSONB NOT NULL DEFAULT '{}'::jsonb
);

CREATE INDEX IF NOT EXISTS idx_experiment_assignments_lookup
  ON experiment_assignments (experiment_id, user_key, assigned_at DESC);

