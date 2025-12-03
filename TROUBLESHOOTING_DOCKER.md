# 🔧 Solución de Problemas con Docker

## Error Actual

```
failed to dial gRPC: rpc error: code = Internal desc = header key "x-docker-expose-session-sharedkey" 
contains value with non-printable ASCII characters
```

Este error indica un problema con Docker Desktop en Windows.

---

## ✅ Soluciones

### Opción 1: Reiniciar Docker Desktop (Más Fácil)

1. **Cerrar Docker Desktop completamente:**
   - Clic derecho en el ícono de Docker en la bandeja del sistema
   - Seleccionar "Quit Docker Desktop"
   - Esperar a que se cierre completamente

2. **Abrir Docker Desktop de nuevo:**
   - Buscar "Docker Desktop" en el menú inicio
   - Ejecutar como Administrador (clic derecho → "Ejecutar como administrador")
   - Esperar a que Docker Engine inicie completamente

3. **Intentar de nuevo:**
   ```powershell
   cd "C:\Users\ferna\OneDrive\Desktop\Actividad de Evaluación 3"
   docker-compose up -d
   ```

### Opción 2: Limpiar y Reiniciar Docker

```powershell
# En PowerShell como Administrador:

# 1. Detener Docker Desktop
Stop-Process -Name "Docker Desktop" -Force

# 2. Esperar 10 segundos
Start-Sleep -Seconds 10

# 3. Iniciar Docker Desktop
Start-Process "C:\Program Files\Docker\Docker\Docker Desktop.exe"

# 4. Esperar a que Docker inicie (30-60 segundos)
Start-Sleep -Seconds 60

# 5. Verificar que Docker funciona
docker ps

# 6. Intentar de nuevo
cd "C:\Users\ferna\OneDrive\Desktop\Actividad de Evaluación 3"
docker-compose up -d
```

### Opción 3: Actualizar Docker Desktop

1. Descargar la última versión de Docker Desktop:
   https://www.docker.com/products/docker-desktop/

2. Cerrar Docker Desktop actual

3. Instalar la nueva versión

4. Reiniciar el sistema

5. Intentar de nuevo

### Opción 4: Usar WSL2 Backend (Recomendado)

1. Abrir Docker Desktop

2. Ir a: Settings → General

3. Activar: "Use the WSL 2 based engine"

4. Aplicar y reiniciar

5. Intentar de nuevo

---

## 🚀 Opción Alternativa: Ejecutar SIN Docker

Si los problemas con Docker persisten, puedes ejecutar el proyecto localmente:

### Paso 1: Instalar PostgreSQL

**Opción A: Descargar e Instalar**
- https://www.postgresql.org/download/windows/
- Instalar PostgreSQL 16
- Usuario: postgres
- Password: postgres123 (o la que elijas)

**Opción B: Usar PostgreSQL portátil**
- Descargar desde: https://www.enterprisedb.com/download-postgresql-binaries

### Paso 2: Configurar Variables de Entorno

Copiar y editar el archivo `.env`:

```powershell
Copy-Item .env.example .env
notepad .env
```

Editar con tus credenciales:
```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=crypto_db
DB_USER=postgres
DB_PASSWORD=tu_password_aqui
```

### Paso 3: Instalar Dependencias Python

```powershell
# Crear entorno virtual (opcional pero recomendado)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Instalar dependencias
pip install -r requirements.txt
```

### Paso 4: Crear la Base de Datos

```powershell
# Conectar a PostgreSQL (ajusta la ruta según tu instalación)
& "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres

# En psql, ejecutar:
CREATE DATABASE crypto_db;
\q
```

### Paso 5: Inicializar el Esquema

```powershell
python init_database.py
```

O manualmente:
```powershell
& "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres -d crypto_db -f database\schema.sql
```

### Paso 6: Ejecutar el Pipeline ETL

```powershell
python main_etl.py -n 50
```

### Paso 7: Levantar el Dashboard

```powershell
streamlit run dashboard\app.py
```

El dashboard estará en: http://localhost:8501

---

## 📋 Script Completo Sin Docker

Guarda esto como `run_local.ps1`:

```powershell
# Script para ejecutar el proyecto localmente sin Docker

Write-Host "Sistema de Monitoreo de Criptomonedas - Ejecución Local" -ForegroundColor Green
Write-Host "================================================================" -ForegroundColor Blue

# Verificar Python
Write-Host "`n[1/5] Verificando Python..." -ForegroundColor Yellow
python --version
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Python no está instalado" -ForegroundColor Red
    exit 1
}

# Verificar PostgreSQL
Write-Host "`n[2/5] Verificando PostgreSQL..." -ForegroundColor Yellow
$pgPath = "C:\Program Files\PostgreSQL\16\bin\psql.exe"
if (Test-Path $pgPath) {
    Write-Host "PostgreSQL encontrado" -ForegroundColor Green
} else {
    Write-Host "Advertencia: PostgreSQL no encontrado en la ubicación estándar" -ForegroundColor Yellow
    Write-Host "Asegúrate de que PostgreSQL esté instalado y corriendo" -ForegroundColor Yellow
}

# Instalar dependencias
Write-Host "`n[3/5] Instalando dependencias de Python..." -ForegroundColor Yellow
pip install -q -r requirements.txt
Write-Host "Dependencias instaladas" -ForegroundColor Green

# Verificar archivo .env
Write-Host "`n[4/5] Verificando configuración..." -ForegroundColor Yellow
if (!(Test-Path .env)) {
    Copy-Item .env.example .env
    Write-Host "Archivo .env creado - Edítalo con tus credenciales de PostgreSQL" -ForegroundColor Yellow
    Write-Host "Presiona Enter cuando hayas editado .env..." -ForegroundColor Cyan
    Read-Host
}

# Ejecutar ETL
Write-Host "`n[5/5] Ejecutando Pipeline ETL..." -ForegroundColor Yellow
python main_etl.py --init-db -n 50

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n================================================================" -ForegroundColor Blue
    Write-Host "¡ETL completado! Iniciando dashboard..." -ForegroundColor Green
    Write-Host "El dashboard se abrirá en: http://localhost:8501" -ForegroundColor Cyan
    Write-Host "Presiona Ctrl+C para detener el servidor" -ForegroundColor Yellow
    Write-Host "================================================================`n" -ForegroundColor Blue
    
    Start-Sleep -Seconds 3
    streamlit run dashboard\app.py
} else {
    Write-Host "`nError en el ETL. Verifica:" -ForegroundColor Red
    Write-Host "  1. PostgreSQL está corriendo" -ForegroundColor Yellow
    Write-Host "  2. Credenciales en .env son correctas" -ForegroundColor Yellow
    Write-Host "  3. La base de datos crypto_db existe" -ForegroundColor Yellow
}
```

Ejecutar con:
```powershell
.\run_local.ps1
```

---

## 🔍 Diagnóstico

Para diagnosticar el problema actual:

```powershell
# Verificar que Docker Desktop está corriendo
Get-Process "Docker Desktop" -ErrorAction SilentlyContinue

# Verificar el servicio
Get-Service com.docker.service

# Ver logs de Docker
docker system info

# Verificar configuración de Docker
docker version
```

---

## 📞 Contacto y Soporte

Si los problemas persisten:

1. **Reinicia tu computadora** (a veces es la solución más simple)

2. **Reinstala Docker Desktop** con la última versión

3. **Usa la alternativa sin Docker** (instrucciones arriba)

4. **Revisa los logs de Docker Desktop**:
   - Clic en el ícono de Docker → Troubleshoot → View logs

---

## ✅ Verificación Rápida

Ejecuta esto para verificar que todo funciona:

```powershell
# Con Docker
docker ps
docker-compose ps

# Sin Docker
python verify_setup.py
```
