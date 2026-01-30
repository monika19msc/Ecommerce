-- CHG: CHG-NEWPROJECT-2026-001
-- LLD: GLOBAL
-- AUTHOR: EnsoMirai+ Agent
-- DATE: 2026-01-30
-- NOTES: 

CREATE TABLE inventory (
    id UUID PRIMARY KEY NOT NULL,
    tenant_id UUID NOT NULL,
    product_id UUID NOT NULL,
    warehouse_id UUID NOT NULL,
    quantity_available INTEGER NOT NULL DEFAULT 0,
    quantity_reserved INTEGER NOT NULL DEFAULT 0,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX idx_inventory_unique_product_id_warehouse_id ON inventory(product_id, warehouse_id);
CREATE INDEX idx_inventory_warehouse_id ON inventory(warehouse_id);
CREATE INDEX idx_inventory_updated_at ON inventory(updated_at);
-- PARTITIONING: HASH (tenant_id)
-- RETENTION: Indefinite

-- ROLLBACK: DROP TABLE inventory;
