-- CHG: CHG-NEWPROJECT-2026-001
-- LLD: GLOBAL
-- AUTHOR: EnsoMirai+ Agent
-- DATE: 2026-01-30
-- NOTES: 

CREATE TABLE payments (
    id UUID PRIMARY KEY NOT NULL,
    tenant_id UUID NOT NULL,
    order_id UUID NOT NULL,
    payment_intent_id VARCHAR(255) UNIQUE NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'INITIATED',
    amount_cents BIGINT NOT NULL,
    currency VARCHAR(3) NOT NULL,
    processed_at TIMESTAMP NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX idx_payments_payment_intent_id ON payments(payment_intent_id);
CREATE UNIQUE INDEX idx_payments_unique_payment_intent_id ON payments(payment_intent_id);
CREATE INDEX idx_payments_order_id ON payments(order_id);
CREATE INDEX idx_payments_status ON payments(status);
-- PARTITIONING: HASH (tenant_id)
-- RETENTION: 7 years

-- ROLLBACK: DROP TABLE payments;
