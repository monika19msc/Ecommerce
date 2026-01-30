-- CHG: CHG-NEWPROJECT-2026-001
-- LLD: GLOBAL
-- AUTHOR: EnsoMirai+ Agent
-- DATE: 2026-01-30
-- NOTES: 

CREATE TABLE carts (
    id UUID PRIMARY KEY NOT NULL,
    tenant_id UUID NOT NULL,
    session_id VARCHAR(255) UNIQUE NOT NULL,
    customer_id UUID NULL,
    last_updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX idx_carts_session_id ON carts(session_id);
CREATE UNIQUE INDEX idx_carts_unique_session_id ON carts(session_id);
CREATE INDEX idx_carts_customer_id ON carts(customer_id);
-- PARTITIONING: HASH (tenant_id)
-- RETENTION: 90 days

-- ROLLBACK: DROP TABLE carts;
