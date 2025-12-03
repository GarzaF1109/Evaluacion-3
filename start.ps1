# ============================================================
# Script de Inicio Rápido - PowerShell
# ============================================================

Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Blue
Write-Host "  Sistema de Monitoreo de Criptomonedas" -ForegroundColor Green
Write-Host "  Configuración Inicial" -ForegroundColor Green
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Blue
Write-Host ""

# Verificar Docker
Write-Host "[1/5] Verificando Docker..." -ForegroundColor Yellow
if (Get-Command docker -ErrorAction SilentlyContinue) {
    Write-Host "✓ Docker está instalado" -ForegroundColor Green
    docker --version
} else {
    Write-Host "✗ Docker no está instalado" -ForegroundColor Red
    Write-Host "Por favor instala Docker Desktop desde: https://www.docker.com/products/docker-desktop" -ForegroundColor Yellow
    exit 1
}

Write-Host ""

# Verificar Docker Compose
Write-Host "[2/5] Verificando Docker Compose..." -ForegroundColor Yellow
if (Get-Command docker-compose -ErrorAction SilentlyContinue) {
    Write-Host "✓ Docker Compose está instalado" -ForegroundColor Green
    docker-compose --version
} else {
    Write-Host "✗ Docker Compose no está instalado" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Crear archivo .env si no existe
Write-Host "[3/5] Configurando variables de entorno..." -ForegroundColor Yellow
if (!(Test-Path .env)) {
    Copy-Item .env.example .env
    Write-Host "✓ Archivo .env creado" -ForegroundColor Green
    Write-Host "  Puedes editar .env para personalizar la configuración" -ForegroundColor Cyan
} else {
    Write-Host "✓ Archivo .env ya existe" -ForegroundColor Green
}

Write-Host ""

# Crear directorios de datos
Write-Host "[4/5] Creando directorios de datos..." -ForegroundColor Yellow
$directories = @("data/raw", "data/processed")
foreach ($dir in $directories) {
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
}
Write-Host "✓ Directorios creados" -ForegroundColor Green

Write-Host ""

# Construir y levantar servicios
Write-Host "[5/5] Iniciando servicios con Docker..." -ForegroundColor Yellow
Write-Host "Esto puede tomar varios minutos la primera vez..." -ForegroundColor Cyan

docker-compose up -d

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Servicios iniciados correctamente" -ForegroundColor Green
    Write-Host ""
    Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Blue
    Write-Host "  ¡Configuración Completada!" -ForegroundColor Green
    Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Blue
    Write-Host ""
    Write-Host "El dashboard estará disponible en: http://localhost:8501" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Comandos útiles:" -ForegroundColor Yellow
    Write-Host "  Ver logs:            docker-compose logs -f" -ForegroundColor White
    Write-Host "  Ejecutar ETL:        docker-compose run --rm etl python main_etl.py" -ForegroundColor White
    Write-Host "  Detener servicios:   docker-compose down" -ForegroundColor White
    Write-Host "  Ver estado:          docker-compose ps" -ForegroundColor White
    Write-Host ""
    Write-Host "Esperando a que los servicios estén listos..." -ForegroundColor Yellow
    Start-Sleep -Seconds 10
    
    # Intentar abrir el navegador
    Write-Host "Abriendo dashboard en el navegador..." -ForegroundColor Yellow
    Start-Process "http://localhost:8501"
} else {
    Write-Host "✗ Error al iniciar los servicios" -ForegroundColor Red
    Write-Host "Revisa los logs con: docker-compose logs" -ForegroundColor Yellow
    exit 1
}
