# Diagrama Entidad-Relación: Sistema de Monitoreo de Criptomonedas

```
┌─────────────────────────────────────────┐
│         CRYPTOCURRENCIES                │
├─────────────────────────────────────────┤
│ 🔑 id (VARCHAR(50)) PK                  │
│    symbol (VARCHAR(10))                 │
│    name (VARCHAR(100))                  │
│    image_url (TEXT)                     │
│    market_cap_rank (INTEGER)            │
│    created_at (TIMESTAMP)               │
│    updated_at (TIMESTAMP)               │
└─────────────────────────────────────────┘
                    │
                    │ 1
                    │
                    │ tiene
                    │
                    │ N
                    ▼
┌─────────────────────────────────────────┐
│          PRICE_HISTORY                  │
├─────────────────────────────────────────┤
│ 🔑 id (SERIAL) PK                       │
│ 🔗 crypto_id (VARCHAR(50)) FK           │
│    price_usd (DECIMAL(20,8))            │
│    market_cap (BIGINT)                  │
│    total_volume (BIGINT)                │
│    price_change_24h (DECIMAL(10,2))     │
│    price_change_7d (DECIMAL(10,2))      │
│    price_change_30d (DECIMAL(10,2))     │
│    ath (DECIMAL(20,8))                  │
│    ath_date (TIMESTAMP)                 │
│    atl (DECIMAL(20,8))                  │
│    atl_date (TIMESTAMP)                 │
│    circulating_supply (DECIMAL(20,2))   │
│    total_supply (DECIMAL(20,2))         │
│    max_supply (DECIMAL(20,2))           │
│    recorded_at (TIMESTAMP)              │
└─────────────────────────────────────────┘
```

## Relaciones

### 1:N - Cryptocurrencies → Price_History
- Una criptomoneda puede tener múltiples registros de precios históricos
- Cada registro de precio pertenece a una única criptomoneda
- **Cardinalidad:** 1 a muchos (1:N)
- **Clave foránea:** `price_history.crypto_id` → `cryptocurrencies.id`
- **ON DELETE:** CASCADE (si se elimina una cripto, se eliminan todos sus registros históricos)

## Descripción de las Tablas

### CRYPTOCURRENCIES (Tabla Maestra)
Almacena el catálogo de criptomonedas que se monitorearan. Contiene información estática o semi-estática que no cambia frecuentemente:
- **id:** Identificador único de CoinGecko (ej: "bitcoin", "ethereum")
- **symbol:** Ticker o símbolo (ej: BTC, ETH)
- **name:** Nombre completo de la criptomoneda
- **image_url:** URL del logo para visualización
- **market_cap_rank:** Posición por capitalización de mercado
- **Timestamps:** Control de auditoría (created_at, updated_at)

### PRICE_HISTORY (Tabla de Hechos)
Registra todas las observaciones de precios y métricas del mercado a lo largo del tiempo. Es una tabla que crece constantemente:
- **Métricas de precio:** price_usd, cambios porcentuales (24h, 7d, 30d)
- **Métricas de mercado:** capitalización, volumen de trading
- **Récords históricos:** ATH (All-Time High), ATL (All-Time Low)
- **Suministro:** circulante, total y máximo de monedas
- **recorded_at:** Timestamp crucial para análisis temporal

## Vista: LATEST_PRICES
Vista optimizada que muestra únicamente el registro más reciente de cada criptomoneda, útil para dashboards en tiempo real.

## Índices Creados
- `idx_crypto_symbol`: Búsqueda rápida por símbolo
- `idx_crypto_rank`: Ordenamiento por ranking
- `idx_price_crypto_id`: Filtrado por criptomoneda
- `idx_price_recorded_at`: Ordenamiento temporal descendente
- `idx_price_crypto_date`: Búsquedas combinadas (cripto + fecha)

## Consideraciones de Diseño
1. **Normalización:** 3FN - Evita redundancia separando información estática de temporal
2. **Escalabilidad:** Diseñado para manejar múltiples inserciones frecuentes
3. **Precisión:** DECIMAL para valores monetarios (evita errores de punto flotante)
4. **Auditoría:** Timestamps automáticos para trazabilidad
5. **Performance:** Índices estratégicos para consultas comunes del dashboard
