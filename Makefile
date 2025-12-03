# ============================================================
# Makefile - Comandos útiles para el proyecto
# ============================================================

.PHONY: help setup docker-up docker-down docker-rebuild etl dashboard clean logs

# Colores para output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[0;33m
RED := \033[0;31m
NC := \033[0m # No Color

help: ## Muestra esta ayuda
	@echo "$(BLUE)════════════════════════════════════════════════════════════$(NC)"
	@echo "$(GREEN)  Sistema de Monitoreo de Criptomonedas - Comandos$(NC)"
	@echo "$(BLUE)════════════════════════════════════════════════════════════$(NC)"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "$(YELLOW)%-20s$(NC) %s\n", $$1, $$2}'

setup: ## Configura el entorno local (instala dependencias)
	@echo "$(BLUE)Instalando dependencias...$(NC)"
	pip install -r requirements.txt
	@echo "$(GREEN)✓ Dependencias instaladas$(NC)"

docker-up: ## Inicia todos los servicios con Docker
	@echo "$(BLUE)Iniciando servicios con Docker Compose...$(NC)"
	docker-compose up -d
	@echo "$(GREEN)✓ Servicios iniciados$(NC)"
	@echo "$(YELLOW)Dashboard disponible en: http://localhost:8501$(NC)"

docker-down: ## Detiene todos los servicios
	@echo "$(BLUE)Deteniendo servicios...$(NC)"
	docker-compose down
	@echo "$(GREEN)✓ Servicios detenidos$(NC)"

docker-rebuild: ## Reconstruye las imágenes Docker
	@echo "$(BLUE)Reconstruyendo imágenes...$(NC)"
	docker-compose build --no-cache
	@echo "$(GREEN)✓ Imágenes reconstruidas$(NC)"

etl: ## Ejecuta el pipeline ETL
	@echo "$(BLUE)Ejecutando pipeline ETL...$(NC)"
	docker-compose run --rm etl python main_etl.py -n 50
	@echo "$(GREEN)✓ ETL completado$(NC)"

etl-init: ## Ejecuta el ETL e inicializa la base de datos
	@echo "$(BLUE)Ejecutando ETL con inicialización de BD...$(NC)"
	docker-compose run --rm etl python main_etl.py --init-db -n 50
	@echo "$(GREEN)✓ ETL e inicialización completados$(NC)"

dashboard: ## Abre el dashboard en el navegador
	@echo "$(BLUE)Abriendo dashboard...$(NC)"
	@start http://localhost:8501

logs: ## Muestra logs de todos los servicios
	docker-compose logs -f

logs-etl: ## Muestra logs del ETL
	docker-compose logs -f etl

logs-dashboard: ## Muestra logs del dashboard
	docker-compose logs -f dashboard

logs-db: ## Muestra logs de la base de datos
	docker-compose logs -f postgres

db-shell: ## Abre shell de PostgreSQL
	docker-compose exec postgres psql -U postgres -d crypto_db

db-backup: ## Crea backup de la base de datos
	@echo "$(BLUE)Creando backup...$(NC)"
	docker-compose exec -T postgres pg_dump -U postgres crypto_db > backup_$(shell date +%Y%m%d_%H%M%S).sql
	@echo "$(GREEN)✓ Backup creado$(NC)"

clean: ## Limpia archivos temporales
	@echo "$(BLUE)Limpiando archivos temporales...$(NC)"
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.log" -delete
	@echo "$(GREEN)✓ Limpieza completada$(NC)"

clean-all: clean docker-down ## Limpia todo incluyendo volúmenes Docker
	@echo "$(RED)⚠ Eliminando todos los datos (incluyendo base de datos)...$(NC)"
	docker-compose down -v
	@echo "$(GREEN)✓ Todo limpiado$(NC)"

status: ## Muestra el estado de los servicios
	@echo "$(BLUE)Estado de los servicios:$(NC)"
	docker-compose ps

restart: ## Reinicia todos los servicios
	@echo "$(BLUE)Reiniciando servicios...$(NC)"
	docker-compose restart
	@echo "$(GREEN)✓ Servicios reiniciados$(NC)"

test-connection: ## Prueba la conexión a la base de datos
	@echo "$(BLUE)Probando conexión a la base de datos...$(NC)"
	docker-compose exec postgres pg_isready -U postgres -d crypto_db
	@echo "$(GREEN)✓ Conexión exitosa$(NC)"

stats: ## Muestra estadísticas de la base de datos
	@echo "$(BLUE)Estadísticas de la base de datos:$(NC)"
	docker-compose exec postgres psql -U postgres -d crypto_db -c "SELECT 'Cryptocurrencies' as tabla, COUNT(*) as registros FROM cryptocurrencies UNION ALL SELECT 'Price History', COUNT(*) FROM price_history;"
