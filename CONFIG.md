# Configuración del Proyecto

Este archivo contiene información de configuración para el proyecto.

## Información del Proyecto

- **Nombre**: Sistema de Monitoreo de Criptomonedas
- **Versión**: 1.0.0
- **Tipo**: Proyecto de Ingeniería de Datos - Pipeline ETL
- **Descripción**: Sistema completo para extracción, transformación y visualización de datos de criptomonedas

## Tecnologías Utilizadas

### Backend
- Python 3.11
- PostgreSQL 16
- psycopg2 2.9.9

### Data Processing
- Pandas 2.1.4
- NumPy 1.26.2

### API & Networking
- Requests 2.31.0
- CoinGecko API (pública)

### Visualización
- Streamlit 1.29.0
- Plotly 5.18.0

### Infraestructura
- Docker & Docker Compose
- PostgreSQL (Dockerizado)

## Estructura del Pipeline ETL

### 1. Extracción (Extract)
- **Fuente**: CoinGecko API
- **Endpoint**: `/coins/markets`
- **Formato**: JSON
- **Frecuencia**: Configurable (recomendado: cada hora)

### 2. Transformación (Transform)
- **Validación**: Tipos de datos, valores nulos, rangos
- **Limpieza**: Normalización de símbolos, fechas, monedas
- **Enriquecimiento**: Cálculo de métricas derivadas
- **Normalización**: Separación en tablas relacionales

### 3. Carga (Load)
- **Destino**: PostgreSQL
- **Método**: UPSERT para cryptocurrencies, INSERT para history
- **Transacciones**: Atómicas con rollback en caso de error

## Modelo de Datos

### Tablas Principales

#### cryptocurrencies
- Tabla maestra de criptomonedas
- Clave primaria: `id` (VARCHAR)
- Relación: 1:N con price_history

#### price_history
- Registros históricos de precios
- Clave primaria: `id` (SERIAL)
- Clave foránea: `crypto_id` → cryptocurrencies(id)

### Vista

#### latest_prices
- Vista materializada de precios más recientes
- Optimizada para consultas del dashboard

## Configuración de Base de Datos

### Conexión
```
Host: localhost (o postgres en Docker)
Port: 5432
Database: crypto_db
User: postgres
Password: [configurable en .env]
```

### Índices
- `idx_crypto_symbol`: Búsqueda por símbolo
- `idx_crypto_rank`: Ordenamiento por ranking
- `idx_price_crypto_id`: Filtrado por criptomoneda
- `idx_price_recorded_at`: Ordenamiento temporal
- `idx_price_crypto_date`: Búsquedas combinadas

## Dashboard

### Puerto
- **Local**: http://localhost:8501
- **Docker**: Mapeado a 8501

### Características
- Actualización automática cada 5 minutos (cache TTL)
- Filtros interactivos
- Visualizaciones responsive
- Consultas optimizadas con índices

### Visualizaciones
1. Métricas generales del mercado (4 KPIs)
2. Tabla de precios en tiempo real
3. Top criptomonedas (gráficos de barras)
4. Evolución temporal (gráfico de líneas)
5. Análisis de rendimiento (scatter plot)

## Variables de Entorno

### Base de Datos
- `DB_HOST`: Host de PostgreSQL
- `DB_PORT`: Puerto (default: 5432)
- `DB_NAME`: Nombre de la BD (default: crypto_db)
- `DB_USER`: Usuario (default: postgres)
- `DB_PASSWORD`: Contraseña

### ETL
- `ETL_TOP_N`: Número de criptos a extraer (default: 50)
- `ETL_SAVE_RAW`: Guardar datos raw (default: true)
- `ETL_SAVE_PROCESSED`: Guardar datos procesados (default: true)

### Streamlit
- `STREAMLIT_SERVER_PORT`: Puerto del dashboard (default: 8501)
- `STREAMLIT_SERVER_ADDRESS`: Dirección (default: 0.0.0.0)

## Logging

### Niveles
- INFO: Operaciones normales
- WARNING: Situaciones anormales pero manejables
- ERROR: Errores que impiden operaciones específicas
- CRITICAL: Errores fatales del sistema

### Archivos de Log
- Ubicación: `data/*.log`
- Formato: `YYYY-MM-DD_HH:MM:SS - MODULE - LEVEL - MESSAGE`
- Rotación: Por fecha

## Límites y Restricciones

### API de CoinGecko
- Límite: 10-50 llamadas/minuto (sin autenticación)
- Timeout: 30 segundos
- Retry: No implementado (evitar ban)

### Base de Datos
- Max conexiones simultáneas: 100 (PostgreSQL default)
- Tamaño estimado: ~1MB por 1000 registros históricos

### Dashboard
- Cache TTL: 300 segundos (5 minutos)
- Max filas en tabla: Todas (paginación del navegador)

## Seguridad

### Credenciales
- Nunca commitear archivos `.env`
- Usar contraseñas fuertes en producción
- Cambiar credenciales default

### Red
- PostgreSQL: Solo expuesto en localhost en producción
- Dashboard: Considerar autenticación para producción

## Mantenimiento

### Respaldo de Base de Datos
```bash
# Crear backup
docker-compose exec -T postgres pg_dump -U postgres crypto_db > backup.sql

# Restaurar backup
docker-compose exec -T postgres psql -U postgres crypto_db < backup.sql
```

### Limpieza de Datos Antiguos
```sql
-- Eliminar registros de más de 90 días
DELETE FROM price_history 
WHERE recorded_at < NOW() - INTERVAL '90 days';

-- Vacuuming (optimización)
VACUUM ANALYZE price_history;
```

### Actualización de Dependencias
```bash
# Actualizar requirements.txt
pip list --outdated
pip install -U <package>
pip freeze > requirements.txt

# Reconstruir imágenes Docker
docker-compose build --no-cache
```

## Troubleshooting

### Problema: ETL falla con error de conexión
**Solución**: Verificar que PostgreSQL esté corriendo y las credenciales sean correctas

### Problema: Dashboard muestra datos vacíos
**Solución**: Ejecutar ETL primero para poblar la base de datos

### Problema: Docker no puede construir imágenes
**Solución**: Actualizar Docker Desktop, limpiar cache con `docker builder prune`

### Problema: Puerto 5432 ya en uso
**Solución**: Detener PostgreSQL local o cambiar puerto en docker-compose.yml

## Recursos Adicionales

- [Documentación de PostgreSQL](https://www.postgresql.org/docs/)
- [CoinGecko API Docs](https://www.coingecko.com/api/documentation)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Docker Compose Reference](https://docs.docker.com/compose/)

## Contacto y Soporte

Para preguntas o problemas:
1. Revisar la documentación en `README.md`
2. Consultar `QUICKSTART.md` para inicio rápido
3. Ejecutar `python verify_setup.py` para diagnóstico

## Licencia

Este proyecto es de código abierto para fines educativos.
