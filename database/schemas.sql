-- ATICE Database Schema (PostgreSQL)

-- ===========================
-- INDICATORS TABLE
-- ===========================
CREATE TABLE IF NOT EXISTS indicators (
    id SERIAL PRIMARY KEY,
    indicator_type VARCHAR(50),
    indicator_value TEXT,
    source VARCHAR(100),
    first_seen TIMESTAMP,
    last_seen TIMESTAMP,
    meta JSONB
);

-- ===========================
-- CORRELATIONS TABLE
-- ===========================
CREATE TABLE IF NOT EXISTS correlations (
    id SERIAL PRIMARY KEY,
    indicator_a INT REFERENCES indicators(id),
    indicator_b INT REFERENCES indicators(id),
    score FLOAT,
    created_at TIMESTAMP DEFAULT now()
);
