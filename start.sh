#!/bin/bash

# ============================================================
# Script de Inicio Rápido - Bash (Linux/Mac)
# ============================================================

BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
RED='\033[0;31m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo -e "${BLUE}═══════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}  Sistema de Monitoreo de Criptomonedas${NC}"
echo -e "${GREEN}  Configuración Inicial${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════════${NC}"
echo ""

# Verificar Docker
echo -e "${YELLOW}[1/5] Verificando Docker...${NC}"
if command -v docker &> /dev/null; then
    echo -e "${GREEN}✓ Docker está instalado${NC}"
    docker --version
else
    echo -e "${RED}✗ Docker no está instalado${NC}"
    echo -e "${YELLOW}Por favor instala Docker desde: https://docs.docker.com/get-docker/${NC}"
    exit 1
fi

echo ""

# Verificar Docker Compose
echo -e "${YELLOW}[2/5] Verificando Docker Compose...${NC}"
if command -v docker-compose &> /dev/null; then
    echo -e "${GREEN}✓ Docker Compose está instalado${NC}"
    docker-compose --version
else
    echo -e "${RED}✗ Docker Compose no está instalado${NC}"
    exit 1
fi

echo ""

# Crear archivo .env si no existe
echo -e "${YELLOW}[3/5] Configurando variables de entorno...${NC}"
if [ ! -f .env ]; then
    cp .env.example .env
    echo -e "${GREEN}✓ Archivo .env creado${NC}"
    echo -e "${CYAN}  Puedes editar .env para personalizar la configuración${NC}"
else
    echo -e "${GREEN}✓ Archivo .env ya existe${NC}"
fi

echo ""

# Crear directorios de datos
echo -e "${YELLOW}[4/5] Creando directorios de datos...${NC}"
mkdir -p data/raw data/processed
echo -e "${GREEN}✓ Directorios creados${NC}"

echo ""

# Construir y levantar servicios
echo -e "${YELLOW}[5/5] Iniciando servicios con Docker...${NC}"
echo -e "${CYAN}Esto puede tomar varios minutos la primera vez...${NC}"

docker-compose up -d

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Servicios iniciados correctamente${NC}"
    echo ""
    echo -e "${BLUE}═══════════════════════════════════════════════════════════${NC}"
    echo -e "${GREEN}  ¡Configuración Completada!${NC}"
    echo -e "${BLUE}═══════════════════════════════════════════════════════════${NC}"
    echo ""
    echo -e "${CYAN}El dashboard estará disponible en: http://localhost:8501${NC}"
    echo ""
    echo -e "${YELLOW}Comandos útiles:${NC}"
    echo -e "  Ver logs:            docker-compose logs -f"
    echo -e "  Ejecutar ETL:        docker-compose run --rm etl python main_etl.py"
    echo -e "  Detener servicios:   docker-compose down"
    echo -e "  Ver estado:          docker-compose ps"
    echo ""
    echo -e "${YELLOW}Esperando a que los servicios estén listos...${NC}"
    sleep 10
    
    # Intentar abrir el navegador (funciona en la mayoría de sistemas)
    if command -v xdg-open &> /dev/null; then
        xdg-open http://localhost:8501
    elif command -v open &> /dev/null; then
        open http://localhost:8501
    else
        echo -e "${CYAN}Abre manualmente: http://localhost:8501${NC}"
    fi
else
    echo -e "${RED}✗ Error al iniciar los servicios${NC}"
    echo -e "${YELLOW}Revisa los logs con: docker-compose logs${NC}"
    exit 1
fi
