-- CHG: CHG-NEWPROJECT-2026-001
-- LLD: GLOBAL
-- AUTHOR: EnsoMirai+ Agent
-- DATE: 2026-01-30
-- NOTES: 

CREATE TABLE coupons (
    code VARCHAR(20) PRIMARY KEY NOT NULL,
    tenant_id UUID NOT NULL,
    discount_type VARCHAR(10) NOT NULL,
    discount_value INTEGER NOT NULL,
    max_uses INTEGER NOT NULL,
    used_count INTEGER NOT NULL DEFAULT 0,
    valid_from TIMESTAMP NOT NULL,
    valid_until TIMESTAMP NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_coupons_tenant_id ON coupons(tenant_id);
CREATE INDEX idx_coupons_valid_until ON coupons(valid_until);
-- PARTITIONING: HASH (tenant_id)
-- RETENTION: Indefinite

-- ROLLBACK: DROP TABLE coupons;
