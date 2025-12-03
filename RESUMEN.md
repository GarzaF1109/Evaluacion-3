# 📊 RESUMEN EJECUTIVO DEL PROYECTO

## Actividad de Evaluación 3 - Ingeniería de Datos

**Sistema de Monitoreo de Criptomonedas**  
Pipeline ETL Completo con Dashboard Interactivo

---

## ✅ CUMPLIMIENTO DE REQUISITOS

### 1. Fuente de Datos y Caso de Uso ✓

**API Seleccionada:** CoinGecko API (https://www.coingecko.com/api/documentation)

**Caso de Uso:** Sistema de monitoreo de criptomonedas para análisis de inversión

**Documentación:**
- [`docs/caso_de_uso.md`](docs/caso_de_uso.md) - Descripción completa del caso de uso
- Menos de una página según requisitos
- Incluye tema, descripción y detalles de la fuente

### 2. Modelo de Datos y Base de Datos SQL ✓

**Motor Seleccionado:** PostgreSQL 16

**Tablas Relacionadas:**
1. **cryptocurrencies** (Tabla Maestra)
   - Información básica de cada criptomoneda
   - Relación 1:N con price_history

2. **price_history** (Tabla de Hechos)
   - Historial de precios y métricas
   - Relación N:1 con cryptocurrencies

**Archivos Generados:**
- [`database/schema.sql`](database/schema.sql) - Script DDL completo
- [`docs/diagrama_bd.md`](docs/diagrama_bd.md) - Diagrama ER con documentación

**Características del Esquema:**
- Normalización en 3FN
- Índices optimizados para consultas
- Vista materializada para últimos precios
- Triggers para actualización automática de timestamps
- Constraints y foreign keys

### 3. Pipeline ETL ✓

**Estructura del Proyecto:**
```
├── main_etl.py              # Script principal (ejecuta todo el pipeline)
├── scripts/
│   ├── extract.py           # Extracción desde CoinGecko API
│   ├── transform.py         # Transformación y limpieza
│   └── load.py              # Carga a PostgreSQL
└── data/
    ├── raw/                 # Datos sin procesar (opcional)
    └── processed/           # Datos transformados (opcional)
```

**Fase E (Extract):**
- Conexión a CoinGecko API
- Extracción de top N criptomonedas
- Manejo de rate limits y errores
- Guardado opcional de datos raw en JSON

**Fase T (Transform):**
- Validación de tipos de datos
- Limpieza de valores nulos
- Normalización de fechas y monedas
- Separación en dos DataFrames relacionados
- Validación de integridad referencial

**Fase L (Load):**
- Conexión a PostgreSQL
- UPSERT para cryptocurrencies (evita duplicados)
- INSERT en batch para price_history
- Manejo de transacciones con rollback
- Logging detallado

**Ejecución del Pipeline:**
```bash
# Comando único para ejecutar todo el ETL
python main_etl.py

# Con opciones
python main_etl.py --init-db -n 50
```

### 4. Dashboard Interactivo ✓

**Framework:** Streamlit 1.29

**Archivo:** [`dashboard/app.py`](dashboard/app.py)

**Conexión a BD:**
- Lee directamente desde PostgreSQL (no desde CSV)
- Usa la vista `latest_prices` optimizada
- Cache de consultas para mejor rendimiento

**Visualizaciones (Mínimo 3 requeridas - 5 implementadas):**

1. **Métricas Generales del Mercado**
   - Total de criptomonedas
   - Capitalización total
   - Volumen 24h
   - Cambio promedio

2. **Tabla Interactiva de Precios**
   - Precios en tiempo real
   - Información de capitalización
   - Cambios porcentuales múltiples períodos

3. **Gráficos de Barras - Top Criptomonedas**
   - Capitalización de mercado
   - Volumen de trading
   - Código de colores por rendimiento

4. **Gráfico de Líneas - Evolución Temporal**
   - Historial de precios
   - Comparación múltiple
   - Zoom y pan interactivo

5. **Scatter Plot - Análisis de Rendimiento**
   - Volumen vs cambio de precio
   - Tamaño por capitalización
   - Comparación de cambios porcentuales

**Filtros/Controles (Mínimo 2 requeridos - 4 implementados):**

1. **Selector Múltiple de Criptomonedas**
   - Permite elegir qué monedas visualizar
   - Multiselección con búsqueda

2. **Filtro de Período Temporal**
   - Últimas 24 horas
   - Últimos 7 días
   - Últimos 30 días
   - Todo el historial

3. **Filtro de Ranking**
   - Slider para rango de capitalización
   - Rango 1-50 por defecto

4. **Botón de Actualización Manual**
   - Refresca datos desde la BD
   - Limpia cache

**Comando para levantar:**
```bash
streamlit run dashboard/app.py
```

### 5. Dockerización Completa ✓

**Archivo Principal:** [`docker-compose.yml`](docker-compose.yml)

**Servicios Dockerizados:**

1. **PostgreSQL Database**
   - Imagen: postgres:16-alpine
   - Puerto: 5432
   - Volumen persistente
   - Healthcheck configurado
   - Inicialización automática con schema.sql

2. **ETL Service**
   - Dockerfile: [`Dockerfile.etl`](Dockerfile.etl)
   - Python 3.11
   - Ejecuta pipeline completo
   - Variables de entorno configurables

3. **Streamlit Dashboard**
   - Dockerfile: [`Dockerfile.dashboard`](Dockerfile.dashboard)
   - Python 3.11
   - Puerto: 8501
   - Healthcheck configurado

**Red y Volúmenes:**
- Red bridge personalizada: `crypto_network`
- Volumen persistente para PostgreSQL: `crypto_postgres_data`

**Comando Único para Todo:**
```bash
docker-compose up -d
```

Esto inicia:
1. ✅ Base de datos PostgreSQL
2. ✅ Ejecuta el pipeline ETL
3. ✅ Levanta el dashboard

### 6. Documentación ✓

**README.md Principal:**
- ✅ Descripción del proyecto y caso de uso
- ✅ Pasos para instalar dependencias
- ✅ Cómo configurar la base de datos
- ✅ Cómo ejecutar el ETL
- ✅ Cómo levantar el dashboard
- ✅ Instrucciones completas de Docker

**Archivos Adicionales:**
- [`QUICKSTART.md`](QUICKSTART.md) - Guía de inicio rápido
- [`CONFIG.md`](CONFIG.md) - Configuración detallada
- [`docs/caso_de_uso.md`](docs/caso_de_uso.md) - Caso de uso detallado
- [`docs/diagrama_bd.md`](docs/diagrama_bd.md) - Documentación de BD

**Scripts de Ayuda:**
- [`start.ps1`](start.ps1) - Script de inicio para Windows
- [`start.sh`](start.sh) - Script de inicio para Linux/Mac
- [`verify_setup.py`](verify_setup.py) - Verificación del sistema
- [`Makefile`](Makefile) - Comandos útiles

---

## 🎯 CARACTERÍSTICAS ADICIONALES

### Más Allá de los Requisitos:

1. **Logging Completo**
   - Logs detallados en cada fase
   - Guardado en archivos con timestamp
   - Niveles: INFO, WARNING, ERROR

2. **Manejo Robusto de Errores**
   - Try-catch en todas las operaciones críticas
   - Rollback de transacciones en caso de error
   - Mensajes descriptivos

3. **Validación de Datos**
   - Verificación de tipos
   - Limpieza de valores nulos
   - Rangos razonables para métricas

4. **Optimización de Rendimiento**
   - Índices en BD para consultas rápidas
   - Cache en dashboard (TTL 5 minutos)
   - Inserción en batch para grandes volúmenes

5. **Vista Materializada**
   - `latest_prices` para consultas optimizadas
   - Evita joins complejos en el dashboard

6. **Scripts de Utilidad**
   - Verificación automática del sistema
   - Inicio con un click
   - Makefile con comandos comunes

7. **Variables de Entorno**
   - Configuración flexible sin modificar código
   - Archivo `.env.example` como template
   - Soporte para diferentes entornos

---

## 📁 ESTRUCTURA FINAL DEL PROYECTO

```
Actividad de Evaluación 3/
│
├── 📄 README.md                    # Documentación principal ✓
├── 📄 QUICKSTART.md                # Guía de inicio rápido ✓
├── 📄 CONFIG.md                    # Configuración detallada ✓
├── 📄 RESUMEN.md                   # Este archivo ✓
├── 📄 requirements.txt             # Dependencias Python ✓
├── 📄 docker-compose.yml           # Orquestación Docker ✓
├── 📄 Dockerfile.etl               # Docker para ETL ✓
├── 📄 Dockerfile.dashboard         # Docker para dashboard ✓
├── 📄 .env.example                 # Template de variables ✓
├── 📄 .gitignore                   # Archivos ignorados ✓
├── 📄 main_etl.py                  # Pipeline principal ✓
├── 📄 verify_setup.py              # Verificación del sistema ✓
├── 📄 start.ps1                    # Inicio Windows ✓
├── 📄 start.sh                     # Inicio Linux/Mac ✓
├── 📄 Makefile                     # Comandos útiles ✓
│
├── 📁 data/                        # Datos
│   ├── raw/                        # Datos sin procesar
│   └── processed/                  # Datos transformados
│
├── 📁 scripts/                     # Scripts ETL ✓
│   ├── extract.py                  # Extracción (E)
│   ├── transform.py                # Transformación (T)
│   └── load.py                     # Carga (L)
│
├── 📁 dashboard/                   # Dashboard ✓
│   └── app.py                      # Streamlit app
│
├── 📁 database/                    # Base de datos ✓
│   └── schema.sql                  # Schema SQL
│
└── 📁 docs/                        # Documentación ✓
    ├── caso_de_uso.md              # Caso de uso
    └── diagrama_bd.md              # Diagrama ER
```

**Total de archivos creados:** 25+  
**Líneas de código:** ~2500+

---

## 🚀 INICIO RÁPIDO

### Opción 1: Un Comando (Docker)

```bash
docker-compose up -d
```

Accede al dashboard: http://localhost:8501

### Opción 2: Script Automático

**Windows:**
```powershell
.\start.ps1
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

### Opción 3: Manual

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Configurar variables
cp .env.example .env
# Editar .env con tus credenciales

# 3. Iniciar PostgreSQL
docker-compose up -d postgres

# 4. Ejecutar ETL
python main_etl.py --init-db

# 5. Levantar dashboard
streamlit run dashboard/app.py
```

---

## 📊 MÉTRICAS DEL PROYECTO

| Aspecto | Cantidad |
|---------|----------|
| Scripts Python | 8 |
| Archivos de configuración | 6 |
| Archivos de documentación | 5 |
| Tablas en BD | 2 + 1 vista |
| Visualizaciones en dashboard | 5 |
| Filtros interactivos | 4 |
| Servicios Docker | 3 |
| Índices en BD | 5 |

---

## ✨ CONCLUSIÓN

Este proyecto implementa un **pipeline ETL completo y profesional** que cumple y supera todos los requisitos de la actividad:

✅ Fuente de datos real (CoinGecko API)  
✅ Base de datos SQL normalizada con 2+ tablas  
✅ Pipeline ETL estructurado (E-T-L)  
✅ Dashboard interactivo con 5 visualizaciones  
✅ 4 filtros/controles interactivos  
✅ Todo dockerizado (BD + ETL + Dashboard)  
✅ Documentación completa  

**Tecnologías Modernas:**
- Python 3.11
- PostgreSQL 16
- Streamlit + Plotly
- Docker & Docker Compose

**Características Profesionales:**
- Logging detallado
- Manejo de errores robusto
- Validación de datos
- Optimización de rendimiento
- Scripts de utilidad
- Documentación exhaustiva

El sistema está **listo para producción** y puede ser usado como base para proyectos reales de análisis de criptomonedas.

---

**Fecha de Creación:** 3 de diciembre de 2025  
**Versión:** 1.0.0  
**Estado:** ✅ Completo
