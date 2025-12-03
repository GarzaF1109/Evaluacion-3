# 📑 ÍNDICE COMPLETO DEL PROYECTO

## Sistema de Monitoreo de Criptomonedas
**Proyecto de Ingeniería de Datos - Pipeline ETL Completo**

---

## 📚 DOCUMENTACIÓN

### Documentos Principales

| Archivo | Descripción | Propósito |
|---------|-------------|-----------|
| **README.md** | Documentación completa del proyecto | Referencia principal, instrucciones detalladas |
| **QUICKSTART.md** | Guía de inicio rápido | Empezar en 5 minutos |
| **RESUMEN.md** | Resumen ejecutivo | Cumplimiento de requisitos |
| **GUIA_VISUAL.md** | Guía visual con diagramas | Entender visualmente el sistema |
| **CONFIG.md** | Configuración avanzada | Personalización y troubleshooting |
| **INDICE.md** | Este archivo | Navegación del proyecto |

### Documentación Técnica

| Archivo | Descripción |
|---------|-------------|
| `docs/caso_de_uso.md` | Descripción del caso de uso (requisito 1) |
| `docs/diagrama_bd.md` | Diagrama ER y documentación de BD (requisito 2) |

---

## 💻 CÓDIGO FUENTE

### Pipeline ETL

| Archivo | Responsabilidad | Líneas |
|---------|-----------------|--------|
| **main_etl.py** | Orquestador principal del pipeline | ~300 |
| `scripts/extract.py` | Extracción desde CoinGecko API | ~200 |
| `scripts/transform.py` | Transformación y validación | ~300 |
| `scripts/load.py` | Carga a PostgreSQL | ~250 |

**Total del Pipeline:** ~1050 líneas

### Dashboard

| Archivo | Responsabilidad | Líneas |
|---------|-----------------|--------|
| `dashboard/app.py` | Dashboard interactivo Streamlit | ~400 |

### Utilidades

| Archivo | Descripción | Líneas |
|---------|-------------|--------|
| `verify_setup.py` | Verificación del sistema | ~250 |
| `init_database.py` | Inicialización de BD | ~150 |

**Total de código Python:** ~1850 líneas

---

## 🗄️ BASE DE DATOS

### Archivos de BD

| Archivo | Descripción | Elementos |
|---------|-------------|-----------|
| `database/schema.sql` | Schema completo de PostgreSQL | 2 tablas, 1 vista, 5 índices, 1 función, 1 trigger |

### Estructura

```sql
-- Tablas
✓ cryptocurrencies (tabla maestra)
✓ price_history (tabla de hechos)

-- Vista
✓ latest_prices (optimización)

-- Índices
✓ idx_crypto_symbol
✓ idx_crypto_rank
✓ idx_price_crypto_id
✓ idx_price_recorded_at
✓ idx_price_crypto_date

-- Funciones
✓ update_updated_at_column()

-- Triggers
✓ update_crypto_timestamp
```

---

## 🐳 INFRAESTRUCTURA DOCKER

### Archivos de Docker

| Archivo | Descripción | Servicio |
|---------|-------------|----------|
| **docker-compose.yml** | Orquestación completa | 3 servicios |
| **Dockerfile.etl** | Imagen para pipeline ETL | Python 3.11 |
| **Dockerfile.dashboard** | Imagen para dashboard | Python 3.11 + Streamlit |

### Servicios

```yaml
✓ postgres       # PostgreSQL 16
✓ etl            # Pipeline ETL (run once)
✓ dashboard      # Streamlit (always on)
```

---

## ⚙️ CONFIGURACIÓN

### Archivos de Configuración

| Archivo | Propósito |
|---------|-----------|
| `requirements.txt` | Dependencias de Python |
| `.env.example` | Template de variables de entorno |
| `.gitignore` | Archivos a ignorar en Git |
| `Makefile` | Comandos útiles (Linux/Mac) |

### Variables de Entorno

```bash
# Base de Datos
DB_HOST=localhost
DB_PORT=5432
DB_NAME=crypto_db
DB_USER=postgres
DB_PASSWORD=postgres123

# ETL
ETL_TOP_N=50
ETL_SAVE_RAW=true
ETL_SAVE_PROCESSED=true
```

---

## 🚀 SCRIPTS DE INICIO

### Scripts Automatizados

| Archivo | Plataforma | Función |
|---------|------------|---------|
| `start.ps1` | Windows PowerShell | Inicio automático |
| `start.sh` | Linux/Mac Bash | Inicio automático |

### Uso

```bash
# Windows
.\start.ps1

# Linux/Mac
chmod +x start.sh
./start.sh
```

---

## 📊 DATOS

### Directorios de Datos

```
data/
├── raw/                  # Datos crudos de la API (JSON)
│   └── crypto_raw_*.json
├── processed/           # Datos transformados (CSV)
│   ├── cryptocurrencies_*.csv
│   └── price_history_*.csv
└── *.log               # Logs del ETL
```

**Nota:** Estos archivos se generan automáticamente y están en `.gitignore`

---

## 📋 LISTA DE CHEQUEO DE REQUISITOS

### ✅ Requisitos Cumplidos

- [x] **1. Fuente de Datos**
  - [x] API pública seleccionada (CoinGecko)
  - [x] Caso de uso documentado
  - [x] Archivo: `docs/caso_de_uso.md`

- [x] **2. Modelo de Datos**
  - [x] Motor SQL: PostgreSQL
  - [x] 2+ tablas relacionadas
  - [x] Schema.sql creado
  - [x] Diagrama ER documentado

- [x] **3. Pipeline ETL**
  - [x] Estructura organizada
  - [x] Script extract.py (E)
  - [x] Script transform.py (T)
  - [x] Script load.py (L)
  - [x] main_etl.py ejecuta todo

- [x] **4. Dashboard Interactivo**
  - [x] Framework: Streamlit
  - [x] Lee directamente de PostgreSQL
  - [x] 5 visualizaciones (3+ requeridas)
  - [x] 4 filtros/controles (2+ requeridos)

- [x] **5. Dockerización**
  - [x] docker-compose.yml
  - [x] PostgreSQL dockerizado
  - [x] ETL dockerizado
  - [x] Dashboard dockerizado
  - [x] Todo funciona con un comando

- [x] **6. Documentación**
  - [x] README.md completo
  - [x] Instrucciones de instalación
  - [x] Configuración de BD
  - [x] Cómo ejecutar ETL
  - [x] Cómo levantar dashboard
  - [x] Todo dockerizado

---

## 🎯 CARACTERÍSTICAS ADICIONALES

### Más Allá de los Requisitos

✨ **Calidad de Código**
- Logging completo en todas las fases
- Manejo robusto de errores
- Docstrings en todas las funciones
- Type hints en parámetros

✨ **Documentación Extra**
- QUICKSTART.md para inicio rápido
- GUIA_VISUAL.md con diagramas ASCII
- CONFIG.md con configuración avanzada
- RESUMEN.md ejecutivo
- INDICE.md de navegación

✨ **Herramientas de Desarrollo**
- verify_setup.py para diagnóstico
- init_database.py para BD
- Scripts de inicio automático
- Makefile con comandos útiles

✨ **Optimizaciones**
- Índices en BD para performance
- Vista materializada (latest_prices)
- Cache en dashboard (TTL 5 min)
- Batch inserts en BD

✨ **Seguridad**
- Variables de entorno
- .gitignore configurado
- Credenciales no en código
- Template .env.example

---

## 📈 ESTADÍSTICAS DEL PROYECTO

### Archivos Creados

| Tipo | Cantidad |
|------|----------|
| Scripts Python | 8 |
| SQL Scripts | 1 |
| Dockerfiles | 3 |
| Documentación Markdown | 8 |
| Scripts de Shell | 2 |
| Archivos de configuración | 5 |
| **TOTAL** | **27 archivos** |

### Líneas de Código

| Lenguaje | Líneas |
|----------|--------|
| Python | ~1850 |
| SQL | ~200 |
| Markdown | ~2500 |
| YAML/Config | ~150 |
| Shell | ~150 |
| **TOTAL** | **~4850 líneas** |

### Tablas y Objetos de BD

| Objeto | Cantidad |
|--------|----------|
| Tablas | 2 |
| Vistas | 1 |
| Índices | 5 |
| Funciones | 1 |
| Triggers | 1 |
| **TOTAL** | **10 objetos** |

---

## 🔍 NAVEGACIÓN RÁPIDA

### Por Tarea

**Quiero empezar rápido:**
1. Lee `QUICKSTART.md`
2. Ejecuta `.\start.ps1` (Windows) o `./start.sh` (Linux/Mac)
3. Abre http://localhost:8501

**Quiero entender el proyecto:**
1. Lee `README.md` (documentación completa)
2. Revisa `GUIA_VISUAL.md` (diagramas)
3. Consulta `docs/caso_de_uso.md`

**Quiero configurar algo:**
1. Lee `CONFIG.md`
2. Edita `.env`
3. Revisa `docker-compose.yml`

**Tengo un problema:**
1. Ejecuta `python verify_setup.py`
2. Revisa la sección "Troubleshooting" en `README.md`
3. Consulta `CONFIG.md` sección "Troubleshooting"

**Quiero modificar el código:**
1. Pipeline ETL: `main_etl.py` y `scripts/`
2. Dashboard: `dashboard/app.py`
3. Base de datos: `database/schema.sql`

---

## 📞 SOPORTE

### Recursos de Ayuda

1. **Documentación del Proyecto**
   - README.md - Guía completa
   - QUICKSTART.md - Inicio rápido
   - CONFIG.md - Configuración

2. **Herramientas de Diagnóstico**
   - `python verify_setup.py` - Verificación
   - `docker-compose logs` - Ver logs
   - `make help` - Comandos disponibles

3. **Documentación Externa**
   - [PostgreSQL Docs](https://www.postgresql.org/docs/)
   - [Streamlit Docs](https://docs.streamlit.io/)
   - [CoinGecko API](https://www.coingecko.com/api/documentation)
   - [Docker Compose](https://docs.docker.com/compose/)

---

## 🎓 CRÉDITOS

**Proyecto:** Sistema de Monitoreo de Criptomonedas  
**Actividad:** Evaluación 3 - Ingeniería de Datos  
**Fecha:** Diciembre 2025  
**Versión:** 1.0.0  

**Tecnologías:**
- Python 3.11
- PostgreSQL 16
- Streamlit 1.29
- Docker & Docker Compose
- CoinGecko API

---

## ✨ RESUMEN

Este proyecto es un **sistema profesional de ingeniería de datos** que incluye:

✅ Pipeline ETL completo y automatizado  
✅ Base de datos relacional optimizada  
✅ Dashboard interactivo con visualizaciones  
✅ Infraestructura completamente dockerizada  
✅ Documentación exhaustiva  
✅ Herramientas de desarrollo y diagnóstico  

**Listo para usar con un solo comando:** `docker-compose up -d`

---

**¡Gracias por usar el Sistema de Monitoreo de Criptomonedas!** 🚀
