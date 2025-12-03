"""
Script para consultar la base de datos de criptomonedas
"""
import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

# Conectar a PostgreSQL
conn = psycopg2.connect(
    host=os.getenv('DB_HOST', 'localhost'),
    port=int(os.getenv('DB_PORT', 5432)),
    database=os.getenv('DB_NAME', 'crypto_db'),
    user=os.getenv('DB_USER', 'postgres'),
    password=os.getenv('DB_PASSWORD', 'postgres')
)

cursor = conn.cursor()

print("\n" + "="*60)
print("📊 ESTADÍSTICAS DE LA BASE DE DATOS")
print("="*60)

# Total de criptomonedas
cursor.execute("SELECT COUNT(*) FROM cryptocurrencies")
total_cryptos = cursor.fetchone()[0]
print(f"\n✅ Total de criptomonedas: {total_cryptos}")

# Total de registros históricos
cursor.execute("SELECT COUNT(*) FROM price_history")
total_history = cursor.fetchone()[0]
print(f"📈 Registros de precios históricos: {total_history}")

# Última actualización
cursor.execute("SELECT MAX(recorded_at) FROM price_history")
last_update = cursor.fetchone()[0]
print(f"🕒 Última actualización: {last_update}")

print("\n" + "="*60)
print("🏆 TOP 5 CRIPTOMONEDAS POR CAPITALIZACIÓN")
print("="*60)

cursor.execute("""
    SELECT 
        rank() OVER (ORDER BY market_cap DESC) as ranking,
        name,
        symbol,
        ROUND(current_price::numeric, 2) as price,
        ROUND((market_cap / 1000000000)::numeric, 2) as market_cap_billions,
        ROUND(price_change_24h::numeric, 2) as change_24h
    FROM latest_prices
    ORDER BY market_cap DESC
    LIMIT 5
""")

print(f"\n{'#':<4} {'Nombre':<15} {'Symbol':<8} {'Precio (USD)':<15} {'Market Cap (B)':<18} {'Cambio 24h':<12}")
print("-"*80)

for row in cursor.fetchall():
    ranking, name, symbol, price, market_cap, change_24h = row
    change_symbol = "📈" if change_24h > 0 else "📉"
    print(f"{ranking:<4} {name:<15} {symbol:<8} ${price:<14} ${market_cap:<17} {change_symbol} {change_24h:>6}%")

print("\n" + "="*60)
print("💰 MAYORES GANANCIAS 24H")
print("="*60)

cursor.execute("""
    SELECT 
        name,
        symbol,
        ROUND(price_change_24h::numeric, 2) as change_24h,
        ROUND(current_price::numeric, 2) as price
    FROM latest_prices
    WHERE price_change_24h > 0
    ORDER BY price_change_24h DESC
    LIMIT 5
""")

for row in cursor.fetchall():
    name, symbol, change, price = row
    print(f"📈 {name:<15} ({symbol:<5}) +{change:>6}%  -  ${price}")

print("\n" + "="*60)
print("📉 MAYORES PÉRDIDAS 24H")
print("="*60)

cursor.execute("""
    SELECT 
        name,
        symbol,
        ROUND(price_change_24h::numeric, 2) as change_24h,
        ROUND(current_price::numeric, 2) as price
    FROM latest_prices
    WHERE price_change_24h < 0
    ORDER BY price_change_24h ASC
    LIMIT 5
""")

for row in cursor.fetchall():
    name, symbol, change, price = row
    print(f"📉 {name:<15} ({symbol:<5}) {change:>7}%  -  ${price}")

print("\n" + "="*60 + "\n")

# Cerrar conexión
cursor.close()
conn.close()
