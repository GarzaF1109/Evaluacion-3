"""
Script Principal del Pipeline ETL
Ejecuta el proceso completo: Extracción -> Transformación -> Carga
"""
import sys
import os
from datetime import datetime
import logging
import argparse

# Añadir el directorio scripts al path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripts'))

from extract import CryptoDataExtractor
from transform import CryptoDataTransformer
from load import CryptoDataLoader

# Configuración de logging
log_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
os.makedirs(log_dir, exist_ok=True)
log_file = os.path.join(log_dir, f'etl_log_{datetime.now().strftime("%Y%m%d")}.log')

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class CryptoETLPipeline:
    """Pipeline ETL completo para datos de criptomonedas"""
    
    def __init__(
        self, 
        top_n: int = 50,
        save_raw: bool = True,
        save_processed: bool = True,
        initialize_db: bool = False
    ):
        self.top_n = top_n
        self.save_raw = save_raw
        self.save_processed = save_processed
        self.initialize_db = initialize_db
        
        # Directorios
        self.raw_dir = "../data/raw"
        self.processed_dir = "../data/processed"
        
        # Componentes del pipeline
        self.extractor = None
        self.transformer = None
        self.loader = None
        
        # Datos
        self.raw_data = None
        self.crypto_df = None
        self.price_df = None
        
        # Estadísticas
        self.stats = {
            'start_time': None,
            'end_time': None,
            'duration_seconds': 0,
            'extracted_records': 0,
            'transformed_records': 0,
            'loaded_records': 0,
            'errors': []
        }
    
    def setup(self):
        """Prepara el entorno para el pipeline"""
        logger.info("="*70)
        logger.info("INICIANDO PIPELINE ETL - SISTEMA DE MONITOREO DE CRIPTOMONEDAS")
        logger.info("="*70)
        
        self.stats['start_time'] = datetime.now()
        
        # Crear directorios si no existen
        os.makedirs(self.raw_dir, exist_ok=True)
        os.makedirs(self.processed_dir, exist_ok=True)
        
        # Inicializar componentes
        self.extractor = CryptoDataExtractor()
        self.transformer = CryptoDataTransformer()
        self.loader = CryptoDataLoader()
        
        logger.info("✓ Pipeline configurado correctamente\n")
    
    def extract(self) -> bool:
        """
        Fase de Extracción
        
        Returns:
            True si la extracción fue exitosa
        """
        logger.info("-" * 70)
        logger.info("FASE 1: EXTRACCIÓN DE DATOS")
        logger.info("-" * 70)
        
        try:
            # Extraer datos de CoinGecko
            self.raw_data = self.extractor.extract_top_cryptocurrencies(
                limit=self.top_n
            )
            
            if not self.raw_data:
                logger.error("✗ No se pudieron extraer datos")
                self.stats['errors'].append("Extracción fallida")
                return False
            
            self.stats['extracted_records'] = len(self.raw_data)
            
            # Guardar datos raw (opcional)
            if self.save_raw:
                self.extractor.save_raw_data(self.raw_data, self.raw_dir)
            
            logger.info(f"✓ Extracción completada: {len(self.raw_data)} registros\n")
            return True
            
        except Exception as e:
            logger.error(f"✗ Error en extracción: {e}")
            self.stats['errors'].append(f"Extracción: {str(e)}")
            return False
        finally:
            self.extractor.close()
    
    def transform(self) -> bool:
        """
        Fase de Transformación
        
        Returns:
            True si la transformación fue exitosa
        """
        logger.info("-" * 70)
        logger.info("FASE 2: TRANSFORMACIÓN DE DATOS")
        logger.info("-" * 70)
        
        try:
            # Transformar datos
            self.crypto_df, self.price_df = self.transformer.transform_raw_data(
                self.raw_data
            )
            
            self.stats['transformed_records'] = len(self.crypto_df) + len(self.price_df)
            
            # Guardar datos transformados (opcional)
            if self.save_processed:
                self.transformer.save_transformed_data(self.processed_dir)
            
            # Mostrar resumen
            summary = self.transformer.get_transformation_summary()
            logger.info(f"✓ Transformación completada:")
            logger.info(f"  - Cryptocurrencies: {len(self.crypto_df)} registros")
            logger.info(f"  - Price history: {len(self.price_df)} registros\n")
            
            return True
            
        except Exception as e:
            logger.error(f"✗ Error en transformación: {e}")
            self.stats['errors'].append(f"Transformación: {str(e)}")
            return False
    
    def load(self) -> bool:
        """
        Fase de Carga
        
        Returns:
            True si la carga fue exitosa
        """
        logger.info("-" * 70)
        logger.info("FASE 3: CARGA DE DATOS A BASE DE DATOS")
        logger.info("-" * 70)
        
        try:
            # Conectar a la base de datos
            if not self.loader.connect():
                logger.error("✗ No se pudo conectar a la base de datos")
                self.stats['errors'].append("Conexión a BD fallida")
                return False
            
            # Inicializar esquema si es necesario
            if self.initialize_db:
                logger.info("Inicializando esquema de base de datos...")
                if not self.loader.initialize_schema():
                    logger.warning("⚠ No se pudo inicializar el esquema (puede que ya exista)")
            
            # Cargar cryptocurrencies
            crypto_count = self.loader.load_cryptocurrencies(self.crypto_df)
            
            # Cargar price_history
            price_count = self.loader.load_price_history(self.price_df)
            
            self.stats['loaded_records'] = crypto_count + price_count
            
            # Obtener estadísticas de la BD
            db_stats = self.loader.get_database_stats()
            
            logger.info(f"✓ Carga completada:")
            logger.info(f"  - Cryptocurrencies: {crypto_count} registros")
            logger.info(f"  - Price history: {price_count} registros")
            logger.info(f"  - Total en BD: {db_stats.get('total_price_records', 0)} registros históricos\n")
            
            return True
            
        except Exception as e:
            logger.error(f"✗ Error en carga: {e}")
            self.stats['errors'].append(f"Carga: {str(e)}")
            return False
        finally:
            self.loader.close()
    
    def run(self) -> bool:
        """
        Ejecuta el pipeline ETL completo
        
        Returns:
            True si el pipeline se ejecutó exitosamente
        """
        self.setup()
        
        # Ejecutar fases del pipeline
        if not self.extract():
            return False
        
        if not self.transform():
            return False
        
        if not self.load():
            return False
        
        # Finalizar
        self.finalize()
        return True
    
    def finalize(self):
        """Finaliza el pipeline y muestra resumen"""
        self.stats['end_time'] = datetime.now()
        self.stats['duration_seconds'] = (
            self.stats['end_time'] - self.stats['start_time']
        ).total_seconds()
        
        logger.info("="*70)
        logger.info("RESUMEN FINAL DEL PIPELINE ETL")
        logger.info("="*70)
        logger.info(f"Inicio: {self.stats['start_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        logger.info(f"Fin: {self.stats['end_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        logger.info(f"Duración: {self.stats['duration_seconds']:.2f} segundos")
        logger.info(f"\nRegistros procesados:")
        logger.info(f"  - Extraídos: {self.stats['extracted_records']}")
        logger.info(f"  - Transformados: {self.stats['transformed_records']}")
        logger.info(f"  - Cargados: {self.stats['loaded_records']}")
        
        if self.stats['errors']:
            logger.warning(f"\n⚠ Errores encontrados: {len(self.stats['errors'])}")
            for error in self.stats['errors']:
                logger.warning(f"  - {error}")
        else:
            logger.info("\n✓ Pipeline ejecutado sin errores")
        
        logger.info("="*70 + "\n")


def main():
    """Función principal con argumentos CLI"""
    parser = argparse.ArgumentParser(
        description='Pipeline ETL para Sistema de Monitoreo de Criptomonedas'
    )
    
    parser.add_argument(
        '-n', '--top-n',
        type=int,
        default=50,
        help='Número de criptomonedas a extraer (default: 50)'
    )
    
    parser.add_argument(
        '--no-save-raw',
        action='store_true',
        help='No guardar datos raw en archivos'
    )
    
    parser.add_argument(
        '--no-save-processed',
        action='store_true',
        help='No guardar datos procesados en archivos'
    )
    
    parser.add_argument(
        '--init-db',
        action='store_true',
        help='Inicializar esquema de base de datos'
    )
    
    args = parser.parse_args()
    
    # Crear y ejecutar pipeline
    pipeline = CryptoETLPipeline(
        top_n=args.top_n,
        save_raw=not args.no_save_raw,
        save_processed=not args.no_save_processed,
        initialize_db=args.init_db
    )
    
    try:
        success = pipeline.run()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        logger.warning("\n⚠ Pipeline interrumpido por el usuario")
        sys.exit(130)
    except Exception as e:
        logger.error(f"\n✗ Error fatal en el pipeline: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
