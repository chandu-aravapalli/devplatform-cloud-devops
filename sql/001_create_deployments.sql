CREATE TABLE IF NOT EXISTS deployments (
    id BIGSERIAL PRIMARY KEY,
    service_name VARCHAR(120) NOT NULL,
    git_sha VARCHAR(40) NOT NULL,
    environment VARCHAR(40) NOT NULL,
    status VARCHAR(30) NOT NULL,
    deployed_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_deployments_service_time
ON deployments(service_name, deployed_at DESC);
