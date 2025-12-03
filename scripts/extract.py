"""
Script de Extracción de Datos (E del ETL)
Obtiene datos de criptomonedas desde la API de CoinGecko
"""
import requests
import json
import time
from datetime import datetime
from typing import List, Dict, Optional
import logging

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class CryptoDataExtractor:
    """Extractor de datos de la API de CoinGecko"""
    
    def __init__(self, base_url: str = "https://api.coingecko.com/api/v3"):
        """
        Inicializa el extractor
        
        Args:
            base_url: URL base de la API de CoinGecko
        """
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'Accept': 'application/json',
            'User-Agent': 'CryptoMonitoring/1.0'
        })
    
    def extract_top_cryptocurrencies(
        self, 
        limit: int = 50,
        vs_currency: str = "usd"
    ) -> Optional[List[Dict]]:
        """
        Extrae información de las top N criptomonedas por capitalización de mercado
        
        Args:
            limit: Número de criptomonedas a extraer (máx 250)
            vs_currency: Moneda de referencia para precios
            
        Returns:
            Lista de diccionarios con datos de criptomonedas o None si hay error
        """
        endpoint = f"{self.base_url}/coins/markets"
        
        params = {
            'vs_currency': vs_currency,
            'order': 'market_cap_desc',
            'per_page': limit,
            'page': 1,
            'sparkline': False,
            'price_change_percentage': '1h,24h,7d,30d'
        }
        
        try:
            logger.info(f"Extrayendo top {limit} criptomonedas de CoinGecko...")
            response = self.session.get(endpoint, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            logger.info(f"✓ Extraídos {len(data)} registros exitosamente")
            
            return data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"✗ Error al extraer datos de CoinGecko: {e}")
            return None
    
    def extract_coin_details(self, coin_id: str) -> Optional[Dict]:
        """
        Extrae información detallada de una criptomoneda específica
        
        Args:
            coin_id: ID de la criptomoneda en CoinGecko (ej: 'bitcoin')
            
        Returns:
            Diccionario con datos detallados o None si hay error
        """
        endpoint = f"{self.base_url}/coins/{coin_id}"
        
        params = {
            'localization': False,
            'tickers': False,
            'community_data': False,
            'developer_data': False
        }
        
        try:
            logger.info(f"Extrayendo detalles de {coin_id}...")
            response = self.session.get(endpoint, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            logger.info(f"✓ Detalles de {coin_id} extraídos")
            
            return data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"✗ Error al extraer detalles de {coin_id}: {e}")
            return None
    
    def save_raw_data(self, data: List[Dict], output_path: str) -> bool:
        """
        Guarda los datos raw en un archivo JSON
        
        Args:
            data: Datos a guardar
            output_path: Ruta del archivo de salida
            
        Returns:
            True si se guardó exitosamente, False en caso contrario
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{output_path}/crypto_raw_{timestamp}.json"
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({
                    'extracted_at': datetime.now().isoformat(),
                    'total_records': len(data),
                    'data': data
                }, f, indent=2, ensure_ascii=False)
            
            logger.info(f"✓ Datos raw guardados en: {filename}")
            return True
            
        except Exception as e:
            logger.error(f"✗ Error al guardar datos raw: {e}")
            return False
    
    def close(self):
        """Cierra la sesión"""
        self.session.close()
        logger.info("Sesión de extracción cerrada")


def main():
    """Función principal de extracción"""
    import os
    
    # Crear directorio de salida si no existe
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(base_dir, "data", "raw")
    os.makedirs(output_dir, exist_ok=True)
    
    # Inicializar extractor
    extractor = CryptoDataExtractor()
    
    try:
        # Extraer top 50 criptomonedas
        crypto_data = extractor.extract_top_cryptocurrencies(limit=50)
        
        if crypto_data:
            # Guardar datos raw
            extractor.save_raw_data(crypto_data, output_dir)
            
            # Mostrar resumen
            print("\n" + "="*60)
            print("RESUMEN DE EXTRACCIÓN")
            print("="*60)
            print(f"Total de criptomonedas extraídas: {len(crypto_data)}")
            print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("\nTop 5 por capitalización:")
            for i, coin in enumerate(crypto_data[:5], 1):
                print(f"  {i}. {coin['name']} ({coin['symbol'].upper()}) - ${coin['current_price']:,.2f}")
            print("="*60 + "\n")
        else:
            print("✗ No se pudieron extraer los datos")
            
    except Exception as e:
        logger.error(f"Error en el proceso de extracción: {e}")
        raise
    finally:
        extractor.close()


if __name__ == "__main__":
    main()
