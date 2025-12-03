# Caso de Uso: Sistema de Monitoreo de Criptomonedas

## Tema
Análisis y monitoreo en tiempo real del mercado de criptomonedas para toma de decisiones de inversión.

## Descripción del Proyecto
Este proyecto implementa un pipeline completo de ingeniería de datos que extrae información actualizada sobre las principales criptomonedas del mercado, procesa y almacena estos datos en una base de datos relacional PostgreSQL, y presenta visualizaciones interactivas a través de un dashboard construido con Streamlit.

## Fuente de Datos
**API Utilizada:** CoinGecko API (https://www.coingecko.com/api/documentation)

CoinGecko es una de las APIs públicas más completas para datos de criptomonedas, proporcionando:
- Precios actuales y históricos de más de 10,000 criptomonedas
- Capitalización de mercado
- Volumen de trading en 24 horas
- Cambios porcentuales en diferentes períodos (1h, 24h, 7d, 30d)
- Información sobre exchanges y pares de trading
- No requiere autenticación para uso básico (límite: 10-50 llamadas/minuto)

## Objetivo
Crear un sistema automatizado que permita a inversores y analistas:
1. Monitorear el desempeño de múltiples criptomonedas en tiempo real
2. Analizar tendencias históricas de precios y volúmenes
3. Comparar el rendimiento entre diferentes activos digitales
4. Identificar oportunidades de inversión mediante visualizaciones interactivas
