# 💰 Sistema de Monitoreo de Criptomonedas

![Python](https://img.shields.io/badge/Python-3.11-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791)
![Streamlit](https://img.shields.io/badge/Streamlit-1.29-FF4B4B)
![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED)

## 📋 Descripción del Proyecto

Este es un **proyecto completo de Ingeniería de Datos** que implementa un pipeline ETL (Extract, Transform, Load) para monitorear el mercado de criptomonedas en tiempo real. El sistema extrae datos de la API de CoinGecko, los procesa y almacena en una base de datos PostgreSQL, y presenta visualizaciones interactivas a través de un dashboard construido con Streamlit.

### 🎯 Caso de Uso

**Sistema de Monitoreo de Criptomonedas para Análisis de Inversión**

El sistema permite a inversores y analistas:
- Monitorear el desempeño de múltiples criptomonedas en tiempo real
- Analizar tendencias históricas de precios y volúmenes
- Comparar el rendimiento entre diferentes activos digitales
- Identificar oportunidades de inversión mediante visualizaciones interactivas

### 🌐 Fuente de Datos

**API:** [CoinGecko API](https://www.coingecko.com/api/documentation)
- Precios actuales y históricos de más de 10,000 criptomonedas
- Capitalización de mercado y volumen de trading
- Cambios porcentuales en diferentes períodos (24h, 7d, 30d)
- No requiere autenticación para uso básico

---

## 🏗️ Arquitectura del Sistema

```
┌──────────────┐      ┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│  CoinGecko   │──────│     ETL      │──────│  PostgreSQL  │──────│   Streamlit  │
│     API      │ HTTP │   Pipeline   │ SQL  │   Database   │ SQL  │  Dashboard   │
└──────────────┘      └──────────────┘      └──────────────┘      └──────────────┘
                           │
                           ├─ Extract.py (Extracción)
                           ├─ Transform.py (Transformación)
                           └─ Load.py (Carga)
```

### Componentes Principales

1. **Pipeline ETL**: Extrae, transforma y carga datos de criptomonedas
2. **Base de Datos PostgreSQL**: Almacena datos en un modelo relacional optimizado
3. **Dashboard Streamlit**: Interfaz interactiva para visualización de datos
4. **Docker**: Todo el sistema está dockerizado para fácil despliegue

---

## 📊 Modelo de Datos

### Diagrama ER

```
┌─────────────────────────┐
│   CRYPTOCURRENCIES      │
├─────────────────────────┤
│ 🔑 id (PK)              │
│    symbol               │
│    name                 │
│    image_url            │
│    market_cap_rank      │
└─────────────────────────┘
            │ 1
            │
            │ N
            ▼
┌─────────────────────────┐
│    PRICE_HISTORY        │
├─────────────────────────┤
│ 🔑 id (PK)              │
│ 🔗 crypto_id (FK)       │
│    price_usd            │
│    market_cap           │
│    total_volume         │
│    price_change_24h     │
│    price_change_7d      │
│    price_change_30d     │
│    ath, atl             │
│    recorded_at          │
└─────────────────────────┘
```

**Ver documentación completa:** [`docs/diagrama_bd.md`](docs/diagrama_bd.md)

---

## 🚀 Inicio Rápido con Docker

### Prerequisitos

- **Docker** y **Docker Compose** instalados
- **Git** (para clonar el repositorio)

### Paso 1: Clonar el Repositorio

```bash
git clone <url-del-repositorio>
cd "Actividad de Evaluación 3"
```

### Paso 2: Levantar el Sistema Completo

```bash
docker-compose up -d
```

Este comando:
1. ✅ Crea y inicia el contenedor de PostgreSQL
2. ✅ Inicializa la base de datos con el esquema
3. ✅ Ejecuta el pipeline ETL para cargar datos iniciales
4. ✅ Levanta el dashboard de Streamlit

### Paso 3: Acceder al Dashboard

Abre tu navegador en: **http://localhost:8501**

### Paso 4: Actualizar Datos (opcional)

Para ejecutar el ETL nuevamente y actualizar los datos:

```bash
docker-compose run --rm etl python main_etl.py -n 50
```

### Paso 5: Detener el Sistema

```bash
docker-compose down
```

Para eliminar también los datos de la base de datos:

```bash
docker-compose down -v
```

---

## 💻 Instalación Local (Sin Docker)

### Prerequisitos

- Python 3.11+
- PostgreSQL 14+
- pip

### Paso 1: Instalar Dependencias

```powershell
# Crear entorno virtual (opcional pero recomendado)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Instalar dependencias
pip install -r requirements.txt
```

### Paso 2: Configurar la Base de Datos

```powershell
# Iniciar PostgreSQL (asegúrate de que esté corriendo)

# Crear la base de datos
psql -U postgres -c "CREATE DATABASE crypto_db;"

# Inicializar el esquema
psql -U postgres -d crypto_db -f database/schema.sql
```

### Paso 3: Configurar Variables de Entorno

```powershell
# Copiar archivo de ejemplo
Copy-Item .env.example .env

# Editar .env con tus credenciales de PostgreSQL
```

### Paso 4: Ejecutar el Pipeline ETL

```powershell
python main_etl.py --init-db -n 50
```

**Opciones disponibles:**
- `-n, --top-n`: Número de criptomonedas a extraer (default: 50)
- `--init-db`: Inicializar esquema de base de datos
- `--no-save-raw`: No guardar datos raw en archivos
- `--no-save-processed`: No guardar datos procesados en archivos

### Paso 5: Levantar el Dashboard

```powershell
cd dashboard
streamlit run app.py
```

El dashboard estará disponible en: **http://localhost:8501**

---

## 📁 Estructura del Proyecto

```
Actividad de Evaluación 3/
│
├── 📄 README.md                    # Este archivo
├── 📄 docker-compose.yml           # Orquestación de contenedores
├── 📄 Dockerfile.etl               # Dockerfile para ETL
├── 📄 Dockerfile.dashboard         # Dockerfile para dashboard
├── 📄 requirements.txt             # Dependencias de Python
├── 📄 .env.example                 # Ejemplo de variables de entorno
├── 📄 .gitignore                   # Archivos ignorados por Git
├── 📄 main_etl.py                  # Script principal del pipeline ETL
│
├── 📁 data/                        # Datos (ignorado por Git)
│   ├── raw/                        # Datos raw de la API
│   ├── processed/                  # Datos transformados
│   └── *.log                       # Logs del ETL
│
├── 📁 scripts/                     # Scripts del pipeline ETL
│   ├── extract.py                  # Extracción de datos (E)
│   ├── transform.py                # Transformación de datos (T)
│   └── load.py                     # Carga a BD (L)
│
├── 📁 dashboard/                   # Dashboard de Streamlit
│   └── app.py                      # Aplicación principal
│
├── 📁 database/                    # Esquema de base de datos
│   └── schema.sql                  # DDL de PostgreSQL
│
└── 📁 docs/                        # Documentación
    ├── caso_de_uso.md              # Descripción del caso de uso
    └── diagrama_bd.md              # Diagrama ER detallado
```

---

## 🎨 Características del Dashboard

### Visualizaciones Incluidas

1. **📊 Métricas Generales del Mercado**
   - Total de criptomonedas monitoreadas
   - Capitalización total del mercado
   - Volumen de trading 24h
   - Cambio promedio del mercado

2. **💰 Tabla de Precios en Tiempo Real**
   - Lista completa con precios actuales
   - Capitalización y volumen
   - Cambios porcentuales (24h, 7d, 30d)

3. **🏆 Top Criptomonedas**
   - Gráficos de barras por capitalización
   - Volumen de trading
   - Códigos de color por rendimiento

4. **📈 Evolución de Precios**
   - Gráfico de líneas temporal
   - Comparación múltiple de criptomonedas
   - Zoom y pan interactivo

5. **📉 Análisis de Rendimiento**
   - Scatter plot de volumen vs cambio
   - Comparación de cambios porcentuales
   - Correlaciones visuales

### Controles Interactivos

1. **Selector de Criptomonedas**: Elige qué monedas visualizar
2. **Filtro de Tiempo**: Selecciona período histórico (24h, 7d, 30d, todo)
3. **Filtro de Ranking**: Rango por capitalización de mercado
4. **Botón de Actualización**: Refresca los datos manualmente

---

## 🔧 Configuración Avanzada

### Variables de Entorno

Edita el archivo `.env` para personalizar:

```bash
# Base de datos
DB_HOST=localhost          # Host de PostgreSQL
DB_PORT=5432              # Puerto de PostgreSQL
DB_NAME=crypto_db         # Nombre de la BD
DB_USER=postgres          # Usuario
DB_PASSWORD=postgres123   # Contraseña

# ETL
ETL_TOP_N=50             # Número de criptos a extraer
ETL_SAVE_RAW=true        # Guardar datos raw
ETL_SAVE_PROCESSED=true  # Guardar datos procesados
```

### Programar Ejecuciones del ETL

**En Windows (Task Scheduler):**

```powershell
# Crear tarea programada que ejecute cada hora
schtasks /create /tn "CryptoETL" /tr "C:\ruta\al\proyecto\venv\Scripts\python.exe C:\ruta\al\proyecto\main_etl.py" /sc hourly
```

**En Linux/Mac (Cron):**

```bash
# Agregar a crontab (cada hora)
0 * * * * cd /ruta/al/proyecto && /ruta/al/proyecto/venv/bin/python main_etl.py
```

**Con Docker:**

```bash
# Ejecutar ETL cada hora usando cron en el host
0 * * * * docker-compose run --rm etl python main_etl.py
```

---

## 🐛 Solución de Problemas

### Error de Conexión a PostgreSQL

```
Error: could not connect to server: Connection refused
```

**Solución:**
1. Verifica que PostgreSQL esté corriendo
2. Confirma las credenciales en `.env`
3. Verifica el puerto (5432 por defecto)

### Error de Límite de Tasa de API

```
Error 429: Too Many Requests
```

**Solución:**
- CoinGecko limita a 10-50 llamadas/minuto
- Espera unos minutos antes de volver a ejecutar
- Considera usar la API con autenticación para mayor límite

### Dashboard no Muestra Datos

**Solución:**
1. Verifica que el ETL se haya ejecutado: `docker-compose logs etl`
2. Confirma que hay datos en la BD:
   ```bash
   docker-compose exec postgres psql -U postgres -d crypto_db -c "SELECT COUNT(*) FROM cryptocurrencies;"
   ```
3. Reinicia el dashboard: `docker-compose restart dashboard`

### Error al Construir Imágenes Docker

```
Error: failed to solve with frontend dockerfile.v0
```

**Solución:**
1. Actualiza Docker Desktop a la última versión
2. Limpia cache: `docker builder prune`
3. Reconstruye: `docker-compose build --no-cache`

---

## 📈 Ejemplos de Uso

### Ejecutar ETL para Top 100 Criptomonedas

```bash
docker-compose run --rm etl python main_etl.py -n 100
```

### Consultar Datos Directamente en PostgreSQL

```bash
# Conectar a la BD
docker-compose exec postgres psql -U postgres -d crypto_db

# Consultas de ejemplo
SELECT name, symbol, price_usd FROM latest_prices LIMIT 10;
SELECT COUNT(*) FROM price_history;
SELECT crypto_id, AVG(price_usd) FROM price_history GROUP BY crypto_id;
```

### Ver Logs del ETL

```bash
docker-compose logs -f etl
```

### Backup de la Base de Datos

```bash
docker-compose exec postgres pg_dump -U postgres crypto_db > backup.sql
```

### Restaurar Backup

```bash
docker-compose exec -T postgres psql -U postgres crypto_db < backup.sql
```

---

## 🧪 Testing

### Probar Extracción

```bash
cd scripts
python extract.py
```

### Probar Transformación

```bash
cd scripts
python transform.py
```

### Probar Carga

```bash
cd scripts
python load.py
```

---

## 📚 Documentación Adicional

- **Caso de Uso Detallado**: [`docs/caso_de_uso.md`](docs/caso_de_uso.md)
- **Diagrama de Base de Datos**: [`docs/diagrama_bd.md`](docs/diagrama_bd.md)
- **Schema SQL**: [`database/schema.sql`](database/schema.sql)

---

## 🛠️ Tecnologías Utilizadas

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| Python | 3.11 | Lenguaje principal |
| PostgreSQL | 16 | Base de datos relacional |
| Streamlit | 1.29 | Framework de dashboard |
| Plotly | 5.18 | Visualizaciones interactivas |
| Pandas | 2.1.4 | Manipulación de datos |
| psycopg2 | 2.9.9 | Driver de PostgreSQL |
| Docker | Latest | Containerización |
| Requests | 2.31.0 | Cliente HTTP para API |

---

## 👥 Autor

**Proyecto de Ingeniería de Datos**  
Actividad de Evaluación 3

---

## 📝 Licencia

Este proyecto es de código abierto para fines educativos.

---

## 🎓 Recursos de Aprendizaje

- [Documentación de PostgreSQL](https://www.postgresql.org/docs/)
- [Documentación de Streamlit](https://docs.streamlit.io/)
- [CoinGecko API Docs](https://www.coingecko.com/api/documentation)
- [Docker Compose Reference](https://docs.docker.com/compose/)
- [Pandas User Guide](https://pandas.pydata.org/docs/user_guide/index.html)

---

## ⭐ Características Destacadas

✅ Pipeline ETL completamente automatizado  
✅ Base de datos PostgreSQL dockerizada  
✅ Dashboard interactivo con Streamlit  
✅ Visualizaciones dinámicas con Plotly  
✅ Filtros y controles interactivos  
✅ Modelo de datos normalizado (3FN)  
✅ Manejo robusto de errores  
✅ Logging detallado  
✅ Documentación completa  
✅ Fácil despliegue con Docker Compose  

---

## 🚀 Próximos Pasos

Ideas para extender el proyecto:

- [ ] Agregar alertas de precio por email/SMS
- [ ] Implementar predicciones con Machine Learning
- [ ] Crear API REST para consultar datos
- [ ] Agregar autenticación al dashboard
- [ ] Implementar caché con Redis
- [ ] Agregar tests unitarios y de integración
- [ ] Crear notebook de análisis exploratorio
- [ ] Implementar CI/CD con GitHub Actions

---

**¿Preguntas o problemas?** Abre un issue en el repositorio.

**¡Gracias por usar el Sistema de Monitoreo de Criptomonedas!** 🎉
