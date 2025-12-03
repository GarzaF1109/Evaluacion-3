-- ============================================================
-- ESQUEMA DE BASE DE DATOS: Sistema de Monitoreo de Criptomonedas
-- Motor: PostgreSQL
-- ============================================================

-- Eliminar tablas si existen (para reiniciar el esquema)
DROP TABLE IF EXISTS price_history CASCADE;
DROP TABLE IF EXISTS cryptocurrencies CASCADE;

-- ============================================================
-- TABLA: cryptocurrencies
-- Descripción: Almacena información básica de cada criptomoneda
-- ============================================================
CREATE TABLE cryptocurrencies (
    id VARCHAR(50) PRIMARY KEY,                    -- Identificador único de CoinGecko
    symbol VARCHAR(10) NOT NULL,                   -- Símbolo de la moneda (BTC, ETH, etc.)
    name VARCHAR(100) NOT NULL,                    -- Nombre completo
    image_url TEXT,                                -- URL de la imagen/logo
    market_cap_rank INTEGER,                       -- Ranking por capitalización de mercado
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,-- Fecha de registro en BD
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- Última actualización
);

-- Índices para optimizar consultas
CREATE INDEX idx_crypto_symbol ON cryptocurrencies(symbol);
CREATE INDEX idx_crypto_rank ON cryptocurrencies(market_cap_rank);

-- ============================================================
-- TABLA: price_history
-- Descripción: Registra el historial de precios y métricas de mercado
-- ============================================================
CREATE TABLE price_history (
    id SERIAL PRIMARY KEY,                         -- ID autoincrementable
    crypto_id VARCHAR(50) NOT NULL,                -- FK a cryptocurrencies
    price_usd DECIMAL(20, 8) NOT NULL,             -- Precio en USD (alta precisión)
    market_cap BIGINT,                             -- Capitalización de mercado
    total_volume BIGINT,                           -- Volumen de trading en 24h
    price_change_24h DECIMAL(10, 2),               -- Cambio de precio en 24h (%)
    price_change_7d DECIMAL(10, 2),                -- Cambio de precio en 7d (%)
    price_change_30d DECIMAL(10, 2),               -- Cambio de precio en 30d (%)
    ath DECIMAL(20, 8),                            -- All-Time High (máximo histórico)
    ath_date TIMESTAMP,                            -- Fecha del ATH
    atl DECIMAL(20, 8),                            -- All-Time Low (mínimo histórico)
    atl_date TIMESTAMP,                            -- Fecha del ATL
    circulating_supply DECIMAL(20, 2),             -- Suministro circulante
    total_supply DECIMAL(20, 2),                   -- Suministro total
    max_supply DECIMAL(20, 2),                     -- Suministro máximo
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,-- Timestamp del registro
    
    -- Clave foránea
    CONSTRAINT fk_crypto
        FOREIGN KEY (crypto_id)
        REFERENCES cryptocurrencies(id)
        ON DELETE CASCADE
);

-- Índices para optimizar consultas temporales y por criptomoneda
CREATE INDEX idx_price_crypto_id ON price_history(crypto_id);
CREATE INDEX idx_price_recorded_at ON price_history(recorded_at DESC);
CREATE INDEX idx_price_crypto_date ON price_history(crypto_id, recorded_at DESC);

-- ============================================================
-- VISTA: latest_prices
-- Descripción: Vista que muestra solo los precios más recientes de cada cripto
-- ============================================================
CREATE OR REPLACE VIEW latest_prices AS
SELECT DISTINCT ON (ph.crypto_id)
    c.id,
    c.name,
    c.symbol,
    c.image_url,
    c.market_cap_rank,
    ph.price_usd,
    ph.market_cap,
    ph.total_volume,
    ph.price_change_24h,
    ph.price_change_7d,
    ph.price_change_30d,
    ph.recorded_at
FROM cryptocurrencies c
INNER JOIN price_history ph ON c.id = ph.crypto_id
ORDER BY ph.crypto_id, ph.recorded_at DESC;

-- ============================================================
-- FUNCIÓN: Actualizar timestamp de cryptocurrencies
-- ============================================================
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Trigger para actualizar automáticamente updated_at
CREATE TRIGGER update_crypto_timestamp
    BEFORE UPDATE ON cryptocurrencies
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- ============================================================
-- Comentarios en las tablas para documentación
-- ============================================================
COMMENT ON TABLE cryptocurrencies IS 'Catálogo de criptomonedas monitoreadas';
COMMENT ON TABLE price_history IS 'Historial de precios y métricas de mercado';
COMMENT ON VIEW latest_prices IS 'Vista con los precios más recientes de cada criptomoneda';
