-- CHG: CHG-NEWPROJECT-2026-001
-- LLD: GLOBAL
-- AUTHOR: EnsoMirai+ Agent
-- DATE: 2026-01-30
-- NOTES: 

CREATE TABLE products (
    id UUID PRIMARY KEY NOT NULL,
    tenant_id UUID NOT NULL,
    sku VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    description TEXT NULL,
    price_cents BIGINT NOT NULL,
    currency VARCHAR(3) NOT NULL DEFAULT 'USD',
    attributes JSONB NOT NULL DEFAULT '{}'::jsonb,
    category_id UUID NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX idx_products_sku ON products(sku);
CREATE UNIQUE INDEX idx_products_unique_sku ON products(sku);
CREATE INDEX idx_products_category_id ON products(category_id);
CREATE INDEX idx_products_attributes ON products(attributes);
-- PARTITIONING: HASH (tenant_id)
-- RETENTION: Indefinite

-- ROLLBACK: DROP TABLE products;
