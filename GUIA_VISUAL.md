# 🎓 Guía Visual del Proyecto

## Estructura del Proyecto

```
📦 Actividad de Evaluación 3
┃
┣━━ 📋 DOCUMENTACIÓN
┃   ┣━━ README.md                 ⭐ Documentación principal
┃   ┣━━ QUICKSTART.md             🚀 Inicio rápido
┃   ┣━━ CONFIG.md                 ⚙️ Configuración detallada
┃   ┣━━ RESUMEN.md                📊 Resumen ejecutivo
┃   ┗━━ GUIA_VISUAL.md            👁️ Esta guía
┃
┣━━ 🐳 DOCKER
┃   ┣━━ docker-compose.yml        🎭 Orquestación de servicios
┃   ┣━━ Dockerfile.etl            🔧 Imagen para ETL
┃   ┗━━ Dockerfile.dashboard      📊 Imagen para Dashboard
┃
┣━━ 🐍 PYTHON
┃   ┣━━ main_etl.py               🎯 Pipeline principal
┃   ┣━━ requirements.txt          📦 Dependencias
┃   ┗━━ verify_setup.py           ✅ Verificación
┃
┣━━ 🔄 SCRIPTS ETL
┃   ┣━━ scripts/
┃   ┃   ┣━━ extract.py            🌐 Extracción API
┃   ┃   ┣━━ transform.py          🔄 Transformación
┃   ┃   ┗━━ load.py               💾 Carga a BD
┃
┣━━ 📊 DASHBOARD
┃   ┗━━ dashboard/
┃       ┗━━ app.py                📈 Streamlit App
┃
┣━━ 🗄️ BASE DE DATOS
┃   ┣━━ database/
┃   ┃   ┗━━ schema.sql            📋 DDL PostgreSQL
┃   ┗━━ docs/
┃       ┣━━ caso_de_uso.md        📝 Caso de uso
┃       ┗━━ diagrama_bd.md        🗺️ Diagrama ER
┃
┣━━ 📁 DATOS
┃   ┗━━ data/
┃       ┣━━ raw/                  📥 Datos crudos
┃       ┗━━ processed/            ✨ Datos limpios
┃
┗━━ 🛠️ UTILIDADES
    ┣━━ start.ps1                 ▶️ Inicio Windows
    ┣━━ start.sh                  ▶️ Inicio Linux/Mac
    ┣━━ Makefile                  🎛️ Comandos útiles
    ┣━━ .env.example              🔐 Variables ejemplo
    ┗━━ .gitignore                🚫 Archivos ignorados
```

---

## 🔄 Flujo del Pipeline ETL

```
┌─────────────────────────────────────────────────────────────────┐
│                         PIPELINE ETL                             │
└─────────────────────────────────────────────────────────────────┘

    1️⃣ EXTRACT                    2️⃣ TRANSFORM                3️⃣ LOAD
    
    🌐 CoinGecko API              🔄 Validación              💾 PostgreSQL
         │                              │                           │
         │ HTTP Request                 │ Limpieza                  │
         ▼                              ▼                           ▼
    📥 JSON Data                   ✨ DataFrame            🗄️ Tablas
         │                              │                           │
         │ 50 Cryptos                   │ 2 DataFrames              │
         ▼                              ▼                           ▼
    💾 data/raw/              📊 Cryptocurrencies       ┌─────────────┐
    crypto_raw.json          📈 Price History          │ cryptos     │
                                                        │ price_hist  │
                                                        └─────────────┘
         │                              │                           │
         └──────────────────────────────┴───────────────────────────┘
                                        │
                                        ▼
                              📊 STREAMLIT DASHBOARD
                                 http://localhost:8501
```

---

## 🗄️ Modelo de Base de Datos

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃   CRYPTOCURRENCIES       ┃  ← Tabla Maestra
┣━━━━━━━━━━━━━━━━━━━━━━━━━━┫
┃ 🔑 id (PK)               ┃
┃    symbol      BTC       ┃
┃    name        Bitcoin   ┃
┃    image_url   🔗        ┃
┃    rank        1         ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━┛
            │ 1
            │ relaciona
            │ N
            ▼
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃     PRICE_HISTORY        ┃  ← Tabla de Hechos
┣━━━━━━━━━━━━━━━━━━━━━━━━━━┫
┃ 🔑 id (PK)               ┃
┃ 🔗 crypto_id (FK)        ┃
┃    price_usd   $45,000   ┃
┃    market_cap  $900B     ┃
┃    volume_24h  $30B      ┃
┃    change_24h  +2.5%     ┃
┃    recorded_at 2024-12   ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

---

## 📊 Dashboard - Visualizaciones

```
╔═══════════════════════════════════════════════════════════════╗
║              💰 CRYPTO MONITOR DASHBOARD                      ║
╚═══════════════════════════════════════════════════════════════╝

┌───────────────────────────────────────────────────────────────┐
│  📈 MÉTRICAS GENERALES                                        │
├─────────────┬─────────────┬─────────────┬───────────────────┤
│ Total       │ Cap. Total  │ Volumen 24h │ Cambio Promedio   │
│ Cryptos: 50 │ $2.5T       │ $120B       │ +2.3%             │
└─────────────┴─────────────┴─────────────┴───────────────────┘

┌───────────────────────────────────────────────────────────────┐
│  💰 TABLA DE PRECIOS                                          │
├──────┬──────────┬────────┬────────────┬──────────┬──────────┤
│ Rank │ Nombre   │ Precio │ Cap.Market │ Vol.24h  │ Chg.24h  │
├──────┼──────────┼────────┼────────────┼──────────┼──────────┤
│  1   │ Bitcoin  │ $45K   │ $900B      │ $30B     │ +2.5% 📈 │
│  2   │ Ethereum │ $2.5K  │ $300B      │ $15B     │ +1.8% 📈 │
│  3   │ Tether   │ $1.00  │ $90B       │ $50B     │ 0.0%     │
└──────┴──────────┴────────┴────────────┴──────────┴──────────┘

┌──────────────────────────┬────────────────────────────────────┐
│  🏆 TOP POR CAP.MERCADO  │  📊 TOP POR VOLUMEN               │
│                          │                                    │
│  ████████████ Bitcoin    │  ████████████ Tether              │
│  ████████ Ethereum       │  ██████████ Bitcoin               │
│  ████ Tether             │  ████████ Ethereum                │
│  ███ BNB                 │  ████ BNB                         │
└──────────────────────────┴────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────┐
│  📈 EVOLUCIÓN DE PRECIOS                                      │
│                                                               │
│   Price                                                       │
│   $50K ┐                                    ╱─╲               │
│   $45K ┤                          ╱─╲     ╱   ╲              │
│   $40K ┤                    ╱─╲  ╱   ╲   ╱     ╲             │
│   $35K ┤              ╱─╲  ╱   ╲╱     ╲─╱                    │
│   $30K └──────┴──────┴──────┴──────┴──────┴──────            │
│        24h    48h    72h    96h   120h   144h                │
│                                                               │
│        ─── Bitcoin  ─── Ethereum  ─── BNB                    │
└───────────────────────────────────────────────────────────────┘

┌──────────────────────────┬────────────────────────────────────┐
│  📉 SCATTER: VOL vs CHG  │  📊 COMPARACIÓN DE CAMBIOS        │
│                          │                                    │
│   Change %               │         24h    7d     30d         │
│    +5% │      ●          │  BTC   ███    ████    █████       │
│    +3% │   ●    ●        │  ETH   ██     ███     ████        │
│    +1% │ ●   ●     ●     │  BNB   ████   █████   ██████      │
│     0% ├────────────     │  SOL   █      ██      ███         │
│    -2% │    ●            │                                    │
│        └─────────        │                                    │
│        Volume            │                                    │
└──────────────────────────┴────────────────────────────────────┘
```

---

## 🎛️ Controles del Dashboard

```
┌─────────────────────────────────────┐
│  ⚙️ FILTROS Y CONTROLES             │
├─────────────────────────────────────┤
│                                     │
│  🔍 Selecciona Criptomonedas:      │
│  ☑ Bitcoin (BTC)                   │
│  ☑ Ethereum (ETH)                  │
│  ☑ BNB (BNB)                       │
│  ☐ Solana (SOL)                    │
│  ☐ Cardano (ADA)                   │
│                                     │
│  📅 Período de Tiempo:              │
│  ( ) Últimas 24 horas              │
│  (●) Últimos 7 días                │
│  ( ) Últimos 30 días               │
│  ( ) Todo el historial             │
│                                     │
│  🎚️ Rango de Ranking:               │
│  ├────●──────────●─────┤           │
│  1            25            50      │
│                                     │
│  🔄 [Actualizar Datos]             │
│                                     │
└─────────────────────────────────────┘
```

---

## 🐳 Arquitectura Docker

```
┌─────────────────────────────────────────────────────────────┐
│                      DOCKER COMPOSE                         │
└─────────────────────────────────────────────────────────────┘

    🐘 PostgreSQL          🔧 ETL Service        📊 Dashboard
    Container              Container             Container
    ┌──────────┐          ┌──────────┐          ┌──────────┐
    │ postgres │          │   etl    │          │streamlit │
    │   :16    │          │  python  │          │  python  │
    │          │◄─────────│  3.11    │          │   3.11   │
    │ Port     │   SQL    │          │          │          │
    │ 5432     │          │ Executes │          │ Port     │
    │          │          │  once    │          │ 8501     │
    └──────────┘          └──────────┘          └──────────┘
         │                                            │
         │                                            │
    🗄️ Volume                                    🌐 Browser
    crypto_data                            http://localhost:8501
    
    ├─── crypto_network (Docker Network) ───┤
```

---

## 🚀 Comandos Esenciales

### Inicio Rápido

```bash
# Todo en uno
docker-compose up -d

# Verificar estado
docker-compose ps

# Ver logs
docker-compose logs -f
```

### ETL

```bash
# Ejecutar ETL
docker-compose run --rm etl python main_etl.py

# Con opciones
docker-compose run --rm etl python main_etl.py -n 100 --init-db
```

### Base de Datos

```bash
# Conectar a PostgreSQL
docker-compose exec postgres psql -U postgres -d crypto_db

# Backup
docker-compose exec -T postgres pg_dump -U postgres crypto_db > backup.sql

# Estadísticas
docker-compose exec postgres psql -U postgres -d crypto_db -c "SELECT COUNT(*) FROM cryptocurrencies;"
```

### Limpieza

```bash
# Detener servicios
docker-compose down

# Eliminar todo (incluyendo datos)
docker-compose down -v
```

---

## 📋 Checklist de Verificación

### Antes de Iniciar

- [ ] Docker Desktop instalado y corriendo
- [ ] Puerto 5432 disponible (PostgreSQL)
- [ ] Puerto 8501 disponible (Streamlit)
- [ ] Archivo `.env` configurado

### Instalación

- [ ] `docker-compose up -d` ejecutado
- [ ] Los 3 servicios están "Up"
- [ ] No hay errores en los logs

### Verificación

- [ ] ETL se ejecutó correctamente
- [ ] Base de datos tiene datos
- [ ] Dashboard accesible en localhost:8501
- [ ] Visualizaciones muestran datos

### Comandos de Verificación

```bash
# 1. Verificar servicios
docker-compose ps
# Todos deben estar "Up"

# 2. Verificar datos en BD
docker-compose exec postgres psql -U postgres -d crypto_db -c \
  "SELECT COUNT(*) FROM cryptocurrencies;"
# Debe retornar > 0

# 3. Verificar logs
docker-compose logs dashboard
# No debe haber errores

# 4. Abrir dashboard
start http://localhost:8501  # Windows
open http://localhost:8501   # Mac
```

---

## 🆘 Solución Rápida de Problemas

### ❌ Error: Puerto ocupado

```bash
# Cambiar puerto en docker-compose.yml
ports:
  - "5433:5432"  # PostgreSQL
  - "8502:8501"  # Streamlit
```

### ❌ Error: No hay datos en dashboard

```bash
# Ejecutar ETL manualmente
docker-compose run --rm etl python main_etl.py

# Reiniciar dashboard
docker-compose restart dashboard
```

### ❌ Error: No se puede conectar a BD

```bash
# Verificar que PostgreSQL esté corriendo
docker-compose ps postgres

# Ver logs de PostgreSQL
docker-compose logs postgres

# Reiniciar servicio
docker-compose restart postgres
```

### ❌ Error: Docker no encontrado

```powershell
# Instalar Docker Desktop
# https://www.docker.com/products/docker-desktop

# Verificar instalación
docker --version
docker-compose --version
```

---

## 🎓 Recursos de Aprendizaje

### Documentación del Proyecto

1. **README.md** - Documentación completa
2. **QUICKSTART.md** - Inicio en 5 minutos
3. **CONFIG.md** - Configuración avanzada
4. **RESUMEN.md** - Resumen ejecutivo

### Tecnologías

- [PostgreSQL Docs](https://www.postgresql.org/docs/)
- [Streamlit Docs](https://docs.streamlit.io/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Pandas Guide](https://pandas.pydata.org/docs/)
- [CoinGecko API](https://www.coingecko.com/api/documentation)

### Comandos Útiles

```bash
# Ver toda la ayuda
make help

# Verificar configuración
python verify_setup.py

# Ejecutar ETL
make etl

# Ver estadísticas de BD
make stats

# Crear backup
make db-backup
```

---

## ✨ ¡Listo para Usar!

Tu proyecto está completo y funcionando. Disfruta analizando el mercado de criptomonedas! 🚀

```
    ₿  Sistema de Monitoreo de Criptomonedas  ₿
    
    📊 Dashboard: http://localhost:8501
    🗄️ Database: localhost:5432
    📝 Docs: README.md
```
