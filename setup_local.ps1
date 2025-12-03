# Script Simple para Ejecutar Localmente

Write-Host "===============================================================" -ForegroundColor Blue
Write-Host " Sistema de Monitoreo de Criptomonedas - Local" -ForegroundColor Green
Write-Host "===============================================================" -ForegroundColor Blue
Write-Host ""

# 1. Verificar Python
Write-Host "[1/4] Verificando Python..." -ForegroundColor Yellow
py --version
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Python no encontrado" -ForegroundColor Red
    exit 1
}
Write-Host "OK: Python encontrado" -ForegroundColor Green
Write-Host ""

# 2. Instalar dependencias
Write-Host "[2/4] Instalando dependencias..." -ForegroundColor Yellow
py -m pip install -q -r requirements.txt
if ($LASTEXITCODE -eq 0) {
    Write-Host "OK: Dependencias instaladas" -ForegroundColor Green
} else {
    Write-Host "Error: No se pudieron instalar dependencias" -ForegroundColor Red
    exit 1
}
Write-Host ""

# 3. Configurar .env
Write-Host "[3/4] Configurando variables de entorno..." -ForegroundColor Yellow
if (!(Test-Path .env)) {
    Copy-Item .env.example .env
    Write-Host "Archivo .env creado" -ForegroundColor Green
    Write-Host ""
    Write-Host "IMPORTANTE: Edita .env con tus credenciales de PostgreSQL" -ForegroundColor Yellow
    Write-Host "Presiona Enter para abrir el editor..." -ForegroundColor Cyan
    Read-Host
    notepad .env
    Write-Host ""
    Write-Host "Presiona Enter cuando hayas guardado los cambios..." -ForegroundColor Cyan
    Read-Host
} else {
    Write-Host "OK: Archivo .env existe" -ForegroundColor Green
}
Write-Host ""

# 4. Menu de opciones
Write-Host "[4/4] Que deseas hacer?" -ForegroundColor Yellow
Write-Host ""
Write-Host "1 - Inicializar BD y ejecutar ETL (primera vez)" -ForegroundColor White
Write-Host "2 - Solo ejecutar ETL" -ForegroundColor White
Write-Host "3 - Solo dashboard" -ForegroundColor White
Write-Host "4 - ETL + Dashboard" -ForegroundColor White
Write-Host ""

$opcion = Read-Host "Selecciona (1-4)"

Write-Host ""
Write-Host "===============================================================" -ForegroundColor Blue

switch ($opcion) {
    "1" {
        Write-Host "Ejecutando ETL con inicializacion de BD..." -ForegroundColor Yellow
        py main_etl.py --init-db -n 50
        if ($LASTEXITCODE -eq 0) {
            Write-Host ""
            Write-Host "ETL completado!" -ForegroundColor Green
            Write-Host ""
            $dash = Read-Host "Levantar dashboard? (s/n)"
            if ($dash -eq "s") {
                Write-Host "Iniciando dashboard en http://localhost:8501" -ForegroundColor Cyan
                streamlit run dashboard\app.py
            }
        }
    }
    "2" {
        Write-Host "Ejecutando ETL..." -ForegroundColor Yellow
        py main_etl.py -n 50
        if ($LASTEXITCODE -eq 0) {
            Write-Host ""
            Write-Host "ETL completado!" -ForegroundColor Green
        }
    }
    "3" {
        Write-Host "Iniciando dashboard en http://localhost:8501" -ForegroundColor Cyan
        Write-Host "Presiona Ctrl+C para detener" -ForegroundColor Yellow
        Write-Host ""
        py -m streamlit run dashboard\app.py
    }
    "4" {
        Write-Host "Ejecutando ETL..." -ForegroundColor Yellow
        py main_etl.py -n 50
        if ($LASTEXITCODE -eq 0) {
            Write-Host ""
            Write-Host "ETL completado!" -ForegroundColor Green
            Write-Host "Iniciando dashboard en http://localhost:8501" -ForegroundColor Cyan
            Write-Host ""
            Start-Sleep -Seconds 2
            py -m streamlit run dashboard\app.py
        }
    }
    default {
        Write-Host "Opcion invalida" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "===============================================================" -ForegroundColor Blue
