"""
Script de Carga de Datos (L del ETL)
Carga datos transformados a la base de datos PostgreSQL
"""
import psycopg2
from psycopg2.extras import execute_values
import pandas as pd
import os
from datetime import datetime
from typing import Tuple
import logging

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class CryptoDataLoader:
    """Cargador de datos a PostgreSQL"""
    
    def __init__(
        self, 
        host: str = None,
        port: int = None,
        database: str = None,
        user: str = None,
        password: str = None
    ):
        """
        Inicializa el cargador con credenciales de BD
        
        Args:
            host: Host de PostgreSQL
            port: Puerto de PostgreSQL
            database: Nombre de la base de datos
            user: Usuario de la BD
            password: Contraseña del usuario
        """
        # Usar variables de entorno si no se proporcionan parámetros
        self.host = host or os.getenv('DB_HOST', 'localhost')
        self.port = port or int(os.getenv('DB_PORT', 5432))
        self.database = database or os.getenv('DB_NAME', 'crypto_db')
        self.user = user or os.getenv('DB_USER', 'postgres')
        self.password = password or os.getenv('DB_PASSWORD', 'postgres')
        
        self.connection = None
        self.cursor = None
    
    def connect(self) -> bool:
        """
        Establece conexión con la base de datos
        
        Returns:
            True si la conexión fue exitosa
        """
        try:
            logger.info(f"Conectando a PostgreSQL en {self.host}:{self.port}...")
            
            self.connection = psycopg2.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password
            )
            
            self.cursor = self.connection.cursor()
            logger.info("✓ Conexión a PostgreSQL establecida")
            
            return True
            
        except psycopg2.Error as e:
            logger.error(f"✗ Error al conectar a PostgreSQL: {e}")
            return False
    
    def initialize_schema(self, schema_file: str = None) -> bool:
        """
        Inicializa el esquema de la base de datos
        
        Args:
            schema_file: Ruta al archivo schema.sql
            
        Returns:
            True si el esquema se creó exitosamente
        """
        if not schema_file:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            schema_file = os.path.join(base_dir, "database", "schema.sql")
        
        try:
            logger.info("Inicializando esquema de base de datos...")
            
            with open(schema_file, 'r', encoding='utf-8') as f:
                schema_sql = f.read()
            
            self.cursor.execute(schema_sql)
            self.connection.commit()
            
            logger.info("✓ Esquema inicializado correctamente")
            return True
            
        except Exception as e:
            logger.error(f"✗ Error al inicializar esquema: {e}")
            self.connection.rollback()
            return False
    
    def load_cryptocurrencies(self, df: pd.DataFrame) -> int:
        """
        Carga datos en la tabla cryptocurrencies usando UPSERT
        
        Args:
            df: DataFrame con datos de criptomonedas
            
        Returns:
            Número de registros insertados/actualizados
        """
        try:
            logger.info(f"Cargando {len(df)} criptomonedas a la BD...")
            
            # Preparar datos para inserción
            records = [
                (
                    row['id'],
                    row['symbol'],
                    row['name'],
                    row['image_url'],
                    int(row['market_cap_rank']) if pd.notna(row['market_cap_rank']) else None
                )
                for _, row in df.iterrows()
            ]
            
            # SQL con UPSERT (INSERT ... ON CONFLICT DO UPDATE)
            insert_sql = """
                INSERT INTO cryptocurrencies (id, symbol, name, image_url, market_cap_rank)
                VALUES %s
                ON CONFLICT (id) 
                DO UPDATE SET
                    symbol = EXCLUDED.symbol,
                    name = EXCLUDED.name,
                    image_url = EXCLUDED.image_url,
                    market_cap_rank = EXCLUDED.market_cap_rank,
                    updated_at = CURRENT_TIMESTAMP
            """
            
            # Ejecutar inserción por lotes
            execute_values(
                self.cursor,
                insert_sql,
                records,
                template="(%s, %s, %s, %s, %s)"
            )
            
            self.connection.commit()
            logger.info(f"✓ {len(records)} criptomonedas cargadas exitosamente")
            
            return len(records)
            
        except Exception as e:
            logger.error(f"✗ Error al cargar cryptocurrencies: {e}")
            self.connection.rollback()
            return 0
    
    def load_price_history(self, df: pd.DataFrame) -> int:
        """
        Carga datos en la tabla price_history
        
        Args:
            df: DataFrame con historial de precios
            
        Returns:
            Número de registros insertados
        """
        try:
            logger.info(f"Cargando {len(df)} registros de precios a la BD...")
            
            # Preparar datos para inserción
            records = []
            for _, row in df.iterrows():
                record = (
                    row['crypto_id'],
                    float(row['price_usd']) if pd.notna(row['price_usd']) else None,
                    int(row['market_cap']) if pd.notna(row['market_cap']) else None,
                    int(row['total_volume']) if pd.notna(row['total_volume']) else None,
                    float(row['price_change_24h']) if pd.notna(row['price_change_24h']) else None,
                    float(row['price_change_7d']) if pd.notna(row['price_change_7d']) else None,
                    float(row['price_change_30d']) if pd.notna(row['price_change_30d']) else None,
                    float(row['ath']) if pd.notna(row['ath']) else None,
                    row['ath_date'] if pd.notna(row['ath_date']) else None,
                    float(row['atl']) if pd.notna(row['atl']) else None,
                    row['atl_date'] if pd.notna(row['atl_date']) else None,
                    float(row['circulating_supply']) if pd.notna(row['circulating_supply']) else None,
                    float(row['total_supply']) if pd.notna(row['total_supply']) else None,
                    float(row['max_supply']) if pd.notna(row['max_supply']) else None,
                    row['recorded_at'] if pd.notna(row['recorded_at']) else datetime.now()
                )
                records.append(record)
            
            # SQL de inserción
            insert_sql = """
                INSERT INTO price_history (
                    crypto_id, price_usd, market_cap, total_volume,
                    price_change_24h, price_change_7d, price_change_30d,
                    ath, ath_date, atl, atl_date,
                    circulating_supply, total_supply, max_supply, recorded_at
                )
                VALUES %s
            """
            
            # Ejecutar inserción por lotes
            execute_values(
                self.cursor,
                insert_sql,
                records,
                template="(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            )
            
            self.connection.commit()
            logger.info(f"✓ {len(records)} registros de precios cargados exitosamente")
            
            return len(records)
            
        except Exception as e:
            logger.error(f"✗ Error al cargar price_history: {e}")
            self.connection.rollback()
            return 0
    
    def get_database_stats(self) -> dict:
        """
        Obtiene estadísticas de la base de datos
        
        Returns:
            Diccionario con estadísticas
        """
        try:
            stats = {}
            
            # Contar criptomonedas
            self.cursor.execute("SELECT COUNT(*) FROM cryptocurrencies")
            stats['total_cryptocurrencies'] = self.cursor.fetchone()[0]
            
            # Contar registros de precios
            self.cursor.execute("SELECT COUNT(*) FROM price_history")
            stats['total_price_records'] = self.cursor.fetchone()[0]
            
            # Obtener registro más reciente
            self.cursor.execute(
                "SELECT MAX(recorded_at) FROM price_history"
            )
            stats['latest_record'] = self.cursor.fetchone()[0]
            
            # Obtener rango de precios
            self.cursor.execute(
                "SELECT MIN(price_usd), MAX(price_usd), AVG(price_usd) FROM price_history"
            )
            min_price, max_price, avg_price = self.cursor.fetchone()
            stats['price_range'] = {
                'min': float(min_price) if min_price else 0,
                'max': float(max_price) if max_price else 0,
                'avg': float(avg_price) if avg_price else 0
            }
            
            return stats
            
        except Exception as e:
            logger.error(f"Error al obtener estadísticas: {e}")
            return {}
    
    def close(self):
        """Cierra la conexión a la base de datos"""
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
        logger.info("Conexión a PostgreSQL cerrada")


def main():
    """Función principal de carga"""
    import glob
    import os
    
    # Directorios
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_dir = os.path.join(base_dir, "data", "processed")
    
    # Buscar archivos transformados más recientes
    crypto_files = glob.glob(f"{input_dir}/cryptocurrencies_*.csv")
    price_files = glob.glob(f"{input_dir}/price_history_*.csv")
    
    if not crypto_files or not price_files:
        logger.error("✗ No se encontraron archivos transformados para cargar")
        return
    
    latest_crypto_file = max(crypto_files, key=os.path.getctime)
    latest_price_file = max(price_files, key=os.path.getctime)
    
    logger.info(f"Cargando datos de:")
    logger.info(f"  - {latest_crypto_file}")
    logger.info(f"  - {latest_price_file}")
    
    # Cargar DataFrames
    crypto_df = pd.read_csv(latest_crypto_file)
    price_df = pd.read_csv(latest_price_file)
    
    # Inicializar loader
    loader = CryptoDataLoader()
    
    try:
        # Conectar a la BD
        if not loader.connect():
            logger.error("✗ No se pudo conectar a la base de datos")
            return
        
        # Inicializar esquema (solo si es necesario)
        # loader.initialize_schema()
        
        # Cargar datos
        crypto_count = loader.load_cryptocurrencies(crypto_df)
        price_count = loader.load_price_history(price_df)
        
        # Obtener estadísticas
        stats = loader.get_database_stats()
        
        # Mostrar resumen
        print("\n" + "="*60)
        print("RESUMEN DE CARGA")
        print("="*60)
        print(f"Criptomonedas cargadas: {crypto_count}")
        print(f"Registros de precios cargados: {price_count}")
        print(f"\nEstadísticas de la BD:")
        print(f"  Total de criptomonedas: {stats.get('total_cryptocurrencies', 0)}")
        print(f"  Total de registros históricos: {stats.get('total_price_records', 0)}")
        if stats.get('latest_record'):
            print(f"  Último registro: {stats['latest_record']}")
        print("="*60 + "\n")
        
    except Exception as e:
        logger.error(f"Error en el proceso de carga: {e}")
        raise
    finally:
        loader.close()


if __name__ == "__main__":
    main()
