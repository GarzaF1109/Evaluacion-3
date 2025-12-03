# Script para ejecutar el proyecto localmente sin Docker

Write-Host "================================================================" -ForegroundColor Blue
Write-Host "  Sistema de Monitoreo de Criptomonedas" -ForegroundColor Green  
Write-Host "  Ejecucion Local (Sin Docker)" -ForegroundColor Green
Write-Host "================================================================" -ForegroundColor Blue
Write-Host ""

# Verificar Python
Write-Host "[1/6] Verificando Python..." -ForegroundColor Yellow
python --version
if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ Error: Python no está instalado" -ForegroundColor Red
    Write-Host "Descarga Python desde: https://www.python.org/downloads/" -ForegroundColor Cyan
    exit 1
}
Write-Host "✓ Python encontrado" -ForegroundColor Green
Write-Host ""

# Verificar PostgreSQL
Write-Host "[2/6] Verificando PostgreSQL..." -ForegroundColor Yellow
$pgPaths = @(
    "C:\Program Files\PostgreSQL\16\bin\psql.exe",
    "C:\Program Files\PostgreSQL\15\bin\psql.exe",
    "C:\Program Files\PostgreSQL\14\bin\psql.exe",
    "C:\PostgreSQL\16\bin\psql.exe"
)

$pgFound = $false
foreach ($path in $pgPaths) {
    if (Test-Path $path) {
        Write-Host "✓ PostgreSQL encontrado en: $path" -ForegroundColor Green
        $global:pgPath = $path
        $pgFound = $true
        break
    }
}

if (-not $pgFound) {
    Write-Host "⚠ PostgreSQL no encontrado en ubicaciones estándar" -ForegroundColor Yellow
    Write-Host "Por favor instala PostgreSQL desde: https://www.postgresql.org/download/windows/" -ForegroundColor Cyan
    Write-Host ""
    $continue = Read-Host "¿PostgreSQL está instalado pero en otra ubicación? (s/n)"
    if ($continue -ne "s") {
        exit 1
    }
}
Write-Host ""

# Crear entorno virtual si no existe
Write-Host "[3/6] Configurando entorno virtual..." -ForegroundColor Yellow
if (!(Test-Path "venv")) {
    python -m venv venv
    Write-Host "✓ Entorno virtual creado" -ForegroundColor Green
} else {
    Write-Host "✓ Entorno virtual ya existe" -ForegroundColor Green
}

# Activar entorno virtual
& .\venv\Scripts\Activate.ps1
Write-Host ""

# Instalar dependencias
Write-Host "[4/6] Instalando dependencias de Python..." -ForegroundColor Yellow
Write-Host "Esto puede tomar un minuto..." -ForegroundColor Cyan
pip install -q -r requirements.txt
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Dependencias instaladas correctamente" -ForegroundColor Green
} else {
    Write-Host "✗ Error al instalar dependencias" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Verificar/crear archivo .env
Write-Host "[5/6] Configurando variables de entorno..." -ForegroundColor Yellow
if (!(Test-Path .env)) {
    Copy-Item .env.example .env
    Write-Host "✓ Archivo .env creado" -ForegroundColor Green
    Write-Host ""
    Write-Host "================================================================" -ForegroundColor Yellow
    Write-Host "  IMPORTANTE: Configura tus credenciales de PostgreSQL" -ForegroundColor Yellow
    Write-Host "================================================================" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Edita el archivo .env con tus credenciales:" -ForegroundColor Cyan
    Write-Host "  DB_HOST=localhost" -ForegroundColor White
    Write-Host "  DB_PORT=5432" -ForegroundColor White
    Write-Host "  DB_NAME=crypto_db" -ForegroundColor White
    Write-Host "  DB_USER=postgres" -ForegroundColor White
    Write-Host "  DB_PASSWORD=tu_password" -ForegroundColor White
    Write-Host ""
    notepad .env
    Write-Host ""
    Write-Host "Presiona Enter cuando hayas guardado los cambios..." -ForegroundColor Cyan
    Read-Host
} else {
    Write-Host "✓ Archivo .env existe" -ForegroundColor Green
}
Write-Host ""

# Verificar/crear base de datos
Write-Host "[6/6] Verificando base de datos..." -ForegroundColor Yellow

# Leer configuración de .env
$envContent = Get-Content .env
$dbUser = ($envContent | Select-String "DB_USER=(.*)").Matches.Groups[1].Value
$dbName = ($envContent | Select-String "DB_NAME=(.*)").Matches.Groups[1].Value

if (-not $dbUser) { $dbUser = "postgres" }
if (-not $dbName) { $dbName = "crypto_db" }

Write-Host "Verificando si la base de datos '$dbName' existe..." -ForegroundColor Cyan

# Intentar crear la base de datos si no existe
if ($pgFound) {
    $createDB = "CREATE DATABASE $dbName;"
    Write-Host "Si ves un error 'database already exists', es normal (significa que ya esta creada)" -ForegroundColor Yellow
    Write-Host ""
    & $pgPath -U $dbUser -c $createDB 2>$null
}

Write-Host ""
Write-Host "================================================================" -ForegroundColor Blue
Write-Host "  Configuración Completada" -ForegroundColor Green
Write-Host "================================================================" -ForegroundColor Blue
Write-Host ""

# Preguntar que hacer
Write-Host "Que deseas hacer?" -ForegroundColor Yellow
Write-Host "1. Inicializar la base de datos y ejecutar ETL" -ForegroundColor White
Write-Host "2. Solo ejecutar el ETL (BD ya inicializada)" -ForegroundColor White
Write-Host "3. Solo levantar el dashboard" -ForegroundColor White
Write-Host "4. Ejecutar todo (ETL + Dashboard)" -ForegroundColor White
Write-Host ""

$choice = Read-Host "Selecciona una opcion (1-4)"

switch ($choice) {
    "1" {
        Write-Host "`nInicializando base de datos y ejecutando ETL..." -ForegroundColor Yellow
        python main_etl.py --init-db -n 50
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "`nETL completado exitosamente!" -ForegroundColor Green
            Write-Host "`nDeseas levantar el dashboard ahora? (s/n)" -ForegroundColor Cyan
            $launchDash = Read-Host
            if ($launchDash -eq "s") {
                Write-Host "`nIniciando dashboard..." -ForegroundColor Yellow
                Write-Host "Dashboard disponible en: http://localhost:8501" -ForegroundColor Cyan
                Write-Host "Presiona Ctrl+C para detener`n" -ForegroundColor Yellow
                streamlit run dashboard\app.py
            }
        } else {
            Write-Host "`nError en el ETL" -ForegroundColor Red
            Write-Host "Verifica las credenciales en el archivo .env" -ForegroundColor Yellow
        }
    }
    
    "2" {
        Write-Host "`nEjecutando ETL..." -ForegroundColor Yellow
        python main_etl.py -n 50
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "`nETL completado!" -ForegroundColor Green
        }
    }
    
    "3" {
        Write-Host "`nIniciando dashboard..." -ForegroundColor Yellow
        Write-Host "Dashboard disponible en: http://localhost:8501" -ForegroundColor Cyan
        Write-Host "Presiona Ctrl+C para detener`n" -ForegroundColor Yellow
        streamlit run dashboard\app.py
    }
    
    "4" {
        Write-Host "`nEjecutando ETL..." -ForegroundColor Yellow
        python main_etl.py -n 50
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "`nETL completado!" -ForegroundColor Green
            Write-Host "`nIniciando dashboard..." -ForegroundColor Yellow
            Write-Host "Dashboard disponible en: http://localhost:8501" -ForegroundColor Cyan
            Write-Host "Presiona Ctrl+C para detener`n" -ForegroundColor Yellow
            Start-Sleep -Seconds 2
            streamlit run dashboard\app.py
        } else {
            Write-Host "`nError en el ETL" -ForegroundColor Red
        }
    }
    
    default {
        Write-Host "`nOpcion no valida" -ForegroundColor Red
    }
}

Write-Host "`n================================================================" -ForegroundColor Blue
Write-Host "  Fin del script" -ForegroundColor Green
Write-Host "================================================================`n" -ForegroundColor Blue
