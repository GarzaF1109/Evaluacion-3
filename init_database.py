"""
Script de Inicialización de Base de Datos
Ejecuta el schema y opcionalmente carga datos de prueba
"""
import psycopg2
import os
import sys

def get_db_connection():
    """Obtiene conexión a PostgreSQL"""
    return psycopg2.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        port=int(os.getenv('DB_PORT', 5432)),
        database=os.getenv('DB_NAME', 'crypto_db'),
        user=os.getenv('DB_USER', 'postgres'),
        password=os.getenv('DB_PASSWORD', 'postgres123')
    )

def initialize_schema(conn):
    """Inicializa el esquema de la base de datos"""
    print("Inicializando esquema de base de datos...")
    
    schema_file = 'database/schema.sql'
    
    if not os.path.exists(schema_file):
        print(f"Error: No se encontró {schema_file}")
        return False
    
    try:
        with open(schema_file, 'r', encoding='utf-8') as f:
            schema_sql = f.read()
        
        cursor = conn.cursor()
        cursor.execute(schema_sql)
        conn.commit()
        cursor.close()
        
        print("✓ Esquema inicializado correctamente")
        return True
        
    except Exception as e:
        print(f"✗ Error al inicializar esquema: {e}")
        conn.rollback()
        return False

def verify_tables(conn):
    """Verifica que las tablas se hayan creado"""
    print("\nVerificando tablas...")
    
    cursor = conn.cursor()
    
    # Verificar tablas
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        AND table_type = 'BASE TABLE'
        ORDER BY table_name;
    """)
    
    tables = cursor.fetchall()
    
    expected_tables = ['cryptocurrencies', 'price_history']
    
    print(f"\nTablas encontradas:")
    for table in tables:
        table_name = table[0]
        if table_name in expected_tables:
            print(f"  ✓ {table_name}")
        else:
            print(f"  ℹ {table_name}")
    
    # Verificar vistas
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.views 
        WHERE table_schema = 'public'
        ORDER BY table_name;
    """)
    
    views = cursor.fetchall()
    
    if views:
        print(f"\nVistas encontradas:")
        for view in views:
            print(f"  ✓ {view[0]}")
    
    cursor.close()
    
    return len(tables) >= len(expected_tables)

def main():
    """Función principal"""
    print("="*60)
    print("Inicialización de Base de Datos")
    print("Sistema de Monitoreo de Criptomonedas")
    print("="*60 + "\n")
    
    try:
        # Conectar a la base de datos
        print("Conectando a PostgreSQL...")
        conn = get_db_connection()
        print("✓ Conexión establecida\n")
        
        # Inicializar esquema
        if not initialize_schema(conn):
            sys.exit(1)
        
        # Verificar tablas
        if not verify_tables(conn):
            print("\n⚠ Advertencia: Algunas tablas pueden estar faltando")
        
        conn.close()
        
        print("\n" + "="*60)
        print("✓ Inicialización completada exitosamente")
        print("="*60)
        print("\nPróximos pasos:")
        print("1. Ejecutar el ETL: python main_etl.py")
        print("2. Levantar el dashboard: streamlit run dashboard/app.py")
        print("="*60 + "\n")
        
        return 0
        
    except psycopg2.OperationalError as e:
        print(f"\n✗ Error de conexión: {e}")
        print("\nAsegúrate de que:")
        print("  1. PostgreSQL esté corriendo")
        print("  2. Las credenciales en .env sean correctas")
        print("  3. La base de datos 'crypto_db' exista")
        return 1
        
    except Exception as e:
        print(f"\n✗ Error inesperado: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
