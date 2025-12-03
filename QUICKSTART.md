# Guía de Inicio Rápido

## 🚀 Opción 1: Usando el Script de Inicio Automático

### En Windows (PowerShell):

```powershell
.\start.ps1
```

### En Linux/Mac:

```bash
chmod +x start.sh
./start.sh
```

El script automáticamente:
1. Verificará que Docker esté instalado
2. Configurará el archivo de variables de entorno
3. Creará los directorios necesarios
4. Iniciará todos los servicios con Docker
5. Abrirá el dashboard en tu navegador

---

## 🐳 Opción 2: Comandos Docker Manuales

### Iniciar todo el sistema:

```bash
docker-compose up -d
```

### Ver el estado de los servicios:

```bash
docker-compose ps
```

### Ver los logs:

```bash
docker-compose logs -f
```

### Detener el sistema:

```bash
docker-compose down
```

---

## 📊 Acceder al Dashboard

Una vez que los servicios estén corriendo, abre tu navegador en:

**http://localhost:8501**

---

## 🔄 Ejecutar el ETL Manualmente

Para actualizar los datos:

```bash
docker-compose run --rm etl python main_etl.py -n 50
```

Opciones disponibles:
- `-n 50`: Obtener las top 50 criptomonedas
- `--init-db`: Inicializar el esquema de la base de datos (solo la primera vez)

---

## 💾 Base de Datos

### Acceder a PostgreSQL:

```bash
docker-compose exec postgres psql -U postgres -d crypto_db
```

### Consultas de ejemplo:

```sql
-- Ver todas las criptomonedas
SELECT * FROM cryptocurrencies;

-- Ver precios más recientes
SELECT * FROM latest_prices LIMIT 10;

-- Ver historial de precios de Bitcoin
SELECT * FROM price_history 
WHERE crypto_id = 'bitcoin' 
ORDER BY recorded_at DESC 
LIMIT 20;

-- Estadísticas
SELECT 
    COUNT(*) as total_cryptos 
FROM cryptocurrencies;

SELECT 
    COUNT(*) as total_registros_historicos 
FROM price_history;
```

---

## 🛑 Detener y Limpiar

### Detener servicios (mantiene los datos):

```bash
docker-compose down
```

### Detener y eliminar todos los datos:

```bash
docker-compose down -v
```

---

## 📝 Archivos Importantes

- `docker-compose.yml` - Configuración de servicios
- `.env` - Variables de entorno (créalo desde `.env.example`)
- `README.md` - Documentación completa
- `database/schema.sql` - Esquema de la base de datos

---

## ❓ Problemas Comunes

### El puerto 5432 ya está en uso

Si tienes PostgreSQL instalado localmente:
1. Detén el servicio local de PostgreSQL
2. O cambia el puerto en `docker-compose.yml` (línea `ports: - "5433:5432"`)

### El puerto 8501 ya está en uso

Cambia el puerto del dashboard en `docker-compose.yml`:
```yaml
ports:
  - "8502:8501"  # Usa 8502 en vez de 8501
```

### Error al conectar a la base de datos

1. Verifica que PostgreSQL esté corriendo: `docker-compose ps`
2. Espera unos segundos para que la BD termine de inicializarse
3. Reinicia el dashboard: `docker-compose restart dashboard`

---

## 📚 Más Información

Para documentación completa, ver [`README.md`](README.md)
