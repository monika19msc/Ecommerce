-- CHG: CHG-NEWPROJECT-2026-001
-- LLD: GLOBAL
-- AUTHOR: EnsoMirai+ Agent
-- DATE: 2026-01-30
-- NOTES: 

CREATE TABLE subscriptions (
    id UUID PRIMARY KEY NOT NULL,
    tenant_id UUID NOT NULL,
    user_id UUID NOT NULL,
    plan_id UUID NOT NULL,
    stripe_sub_id VARCHAR(255) UNIQUE NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
    current_period_start TIMESTAMP NOT NULL,
    current_period_end TIMESTAMP NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX idx_subscriptions_stripe_sub_id ON subscriptions(stripe_sub_id);
CREATE INDEX idx_subscriptions_user_id ON subscriptions(user_id);
CREATE INDEX idx_subscriptions_plan_id ON subscriptions(plan_id);
CREATE UNIQUE INDEX idx_subscriptions_unique_stripe_sub_id ON subscriptions(stripe_sub_id);
-- PARTITIONING: HASH (tenant_id)
-- RETENTION: Indefinite

-- ROLLBACK: DROP TABLE subscriptions;
