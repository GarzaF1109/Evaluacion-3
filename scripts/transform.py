"""
Script de Transformación de Datos (T del ETL)
Limpia, valida y transforma los datos extraídos de CoinGecko
"""
import pandas as pd
import numpy as np
from datetime import datetime
from typing import Dict, List, Tuple
import logging

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class CryptoDataTransformer:
    """Transformador de datos de criptomonedas"""
    
    def __init__(self):
        """Inicializa el transformador"""
        self.cryptocurrencies_df = None
        self.price_history_df = None
    
    def transform_raw_data(self, raw_data: List[Dict]) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """
        Transforma datos raw en dos DataFrames normalizados
        
        Args:
            raw_data: Lista de diccionarios con datos raw de CoinGecko
            
        Returns:
            Tupla con (cryptocurrencies_df, price_history_df)
        """
        logger.info(f"Iniciando transformación de {len(raw_data)} registros...")
        
        # Transformar tabla de criptomonedas (datos maestros)
        self.cryptocurrencies_df = self._transform_cryptocurrencies(raw_data)
        
        # Transformar tabla de historial de precios (datos de hechos)
        self.price_history_df = self._transform_price_history(raw_data)
        
        logger.info("✓ Transformación completada")
        
        return self.cryptocurrencies_df, self.price_history_df
    
    def _transform_cryptocurrencies(self, raw_data: List[Dict]) -> pd.DataFrame:
        """
        Transforma datos a la estructura de la tabla cryptocurrencies
        
        Args:
            raw_data: Datos raw de CoinGecko
            
        Returns:
            DataFrame con estructura de cryptocurrencies
        """
        logger.info("Transformando tabla 'cryptocurrencies'...")
        
        crypto_records = []
        
        for coin in raw_data:
            record = {
                'id': coin.get('id'),
                'symbol': coin.get('symbol', '').upper(),
                'name': coin.get('name'),
                'image_url': coin.get('image'),
                'market_cap_rank': coin.get('market_cap_rank')
            }
            crypto_records.append(record)
        
        df = pd.DataFrame(crypto_records)
        
        # Validación y limpieza
        df = self._validate_cryptocurrencies(df)
        
        logger.info(f"✓ {len(df)} criptomonedas transformadas")
        
        return df
    
    def _transform_price_history(self, raw_data: List[Dict]) -> pd.DataFrame:
        """
        Transforma datos a la estructura de la tabla price_history
        
        Args:
            raw_data: Datos raw de CoinGecko
            
        Returns:
            DataFrame con estructura de price_history
        """
        logger.info("Transformando tabla 'price_history'...")
        
        price_records = []
        current_timestamp = datetime.now()
        
        for coin in raw_data:
            record = {
                'crypto_id': coin.get('id'),
                'price_usd': coin.get('current_price'),
                'market_cap': coin.get('market_cap'),
                'total_volume': coin.get('total_volume'),
                'price_change_24h': coin.get('price_change_percentage_24h'),
                'price_change_7d': coin.get('price_change_percentage_7d_in_currency'),
                'price_change_30d': coin.get('price_change_percentage_30d_in_currency'),
                'ath': coin.get('ath'),
                'ath_date': coin.get('ath_date'),
                'atl': coin.get('atl'),
                'atl_date': coin.get('atl_date'),
                'circulating_supply': coin.get('circulating_supply'),
                'total_supply': coin.get('total_supply'),
                'max_supply': coin.get('max_supply'),
                'recorded_at': current_timestamp
            }
            price_records.append(record)
        
        df = pd.DataFrame(price_records)
        
        # Validación y limpieza
        df = self._validate_price_history(df)
        
        logger.info(f"✓ {len(df)} registros de precios transformados")
        
        return df
    
    def _validate_cryptocurrencies(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Valida y limpia el DataFrame de cryptocurrencies
        
        Args:
            df: DataFrame a validar
            
        Returns:
            DataFrame validado y limpio
        """
        logger.info("Validando datos de cryptocurrencies...")
        
        initial_count = len(df)
        
        # Eliminar registros sin ID (campo obligatorio)
        df = df.dropna(subset=['id'])
        
        # Eliminar duplicados por ID
        df = df.drop_duplicates(subset=['id'], keep='first')
        
        # Rellenar valores nulos en campos opcionales
        df['symbol'] = df['symbol'].fillna('UNKNOWN')
        df['name'] = df['name'].fillna('Unknown')
        df['image_url'] = df['image_url'].fillna('')
        df['market_cap_rank'] = df['market_cap_rank'].fillna(0).astype(int)
        
        # Validar longitud de campos
        df = df[df['id'].str.len() <= 50]
        df = df[df['symbol'].str.len() <= 10]
        df = df[df['name'].str.len() <= 100]
        
        final_count = len(df)
        
        if initial_count != final_count:
            logger.warning(f"⚠ {initial_count - final_count} registros eliminados durante validación")
        
        logger.info("✓ Validación de cryptocurrencies completada")
        
        return df
    
    def _validate_price_history(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Valida y limpia el DataFrame de price_history
        
        Args:
            df: DataFrame a validar
            
        Returns:
            DataFrame validado y limpio
        """
        logger.info("Validando datos de price_history...")
        
        initial_count = len(df)
        
        # Eliminar registros sin crypto_id o precio
        df = df.dropna(subset=['crypto_id', 'price_usd'])
        
        # Eliminar precios negativos o cero
        df = df[df['price_usd'] > 0]
        
        # Convertir fechas a timestamp
        for date_col in ['ath_date', 'atl_date']:
            if date_col in df.columns:
                df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
        
        # Rellenar valores nulos en columnas numéricas con 0
        numeric_cols = [
            'market_cap', 'total_volume', 'price_change_24h', 
            'price_change_7d', 'price_change_30d',
            'circulating_supply', 'total_supply', 'max_supply'
        ]
        
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
        
        # Rellenar valores nulos en ATH/ATL
        df['ath'] = df['ath'].fillna(df['price_usd'])
        df['atl'] = df['atl'].fillna(df['price_usd'])
        
        # Validar rangos razonables para cambios porcentuales (-100% a infinito)
        for change_col in ['price_change_24h', 'price_change_7d', 'price_change_30d']:
            if change_col in df.columns:
                df[change_col] = df[change_col].clip(lower=-100)
        
        final_count = len(df)
        
        if initial_count != final_count:
            logger.warning(f"⚠ {initial_count - final_count} registros eliminados durante validación")
        
        logger.info("✓ Validación de price_history completada")
        
        return df
    
    def save_transformed_data(self, output_path: str) -> bool:
        """
        Guarda los datos transformados en archivos CSV
        
        Args:
            output_path: Directorio de salida
            
        Returns:
            True si se guardó exitosamente
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # Guardar cryptocurrencies
            crypto_file = f"{output_path}/cryptocurrencies_{timestamp}.csv"
            self.cryptocurrencies_df.to_csv(crypto_file, index=False)
            logger.info(f"✓ Cryptocurrencies guardado en: {crypto_file}")
            
            # Guardar price_history
            price_file = f"{output_path}/price_history_{timestamp}.csv"
            self.price_history_df.to_csv(price_file, index=False)
            logger.info(f"✓ Price history guardado en: {price_file}")
            
            return True
            
        except Exception as e:
            logger.error(f"✗ Error al guardar datos transformados: {e}")
            return False
    
    def get_transformation_summary(self) -> Dict:
        """
        Genera un resumen de la transformación
        
        Returns:
            Diccionario con estadísticas de la transformación
        """
        summary = {
            'cryptocurrencies': {
                'total_records': len(self.cryptocurrencies_df),
                'columns': list(self.cryptocurrencies_df.columns),
                'null_values': self.cryptocurrencies_df.isnull().sum().to_dict()
            },
            'price_history': {
                'total_records': len(self.price_history_df),
                'columns': list(self.price_history_df.columns),
                'null_values': self.price_history_df.isnull().sum().to_dict(),
                'price_stats': {
                    'min_price': float(self.price_history_df['price_usd'].min()),
                    'max_price': float(self.price_history_df['price_usd'].max()),
                    'avg_price': float(self.price_history_df['price_usd'].mean())
                }
            }
        }
        
        return summary


def main():
    """Función principal de transformación"""
    import json
    import os
    import glob
    
    # Directorios
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_dir = os.path.join(base_dir, "data", "raw")
    output_dir = os.path.join(base_dir, "data", "processed")
    os.makedirs(output_dir, exist_ok=True)
    
    # Buscar el archivo raw más reciente
    raw_files = glob.glob(f"{input_dir}/crypto_raw_*.json")
    
    if not raw_files:
        logger.error("✗ No se encontraron archivos raw para transformar")
        return
    
    latest_file = max(raw_files, key=os.path.getctime)
    logger.info(f"Procesando archivo: {latest_file}")
    
    # Cargar datos raw
    with open(latest_file, 'r', encoding='utf-8') as f:
        raw_json = json.load(f)
        raw_data = raw_json['data']
    
    # Inicializar transformador
    transformer = CryptoDataTransformer()
    
    try:
        # Transformar datos
        crypto_df, price_df = transformer.transform_raw_data(raw_data)
        
        # Guardar datos transformados
        transformer.save_transformed_data(output_dir)
        
        # Mostrar resumen
        summary = transformer.get_transformation_summary()
        
        print("\n" + "="*60)
        print("RESUMEN DE TRANSFORMACIÓN")
        print("="*60)
        print(f"Criptomonedas: {summary['cryptocurrencies']['total_records']} registros")
        print(f"Historial de precios: {summary['price_history']['total_records']} registros")
        print(f"\nEstadísticas de precios:")
        print(f"  Precio mínimo: ${summary['price_history']['price_stats']['min_price']:,.8f}")
        print(f"  Precio máximo: ${summary['price_history']['price_stats']['max_price']:,.2f}")
        print(f"  Precio promedio: ${summary['price_history']['price_stats']['avg_price']:,.2f}")
        print("="*60 + "\n")
        
    except Exception as e:
        logger.error(f"Error en el proceso de transformación: {e}")
        raise


if __name__ == "__main__":
    main()
