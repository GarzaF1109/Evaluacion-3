"""
Script de Verificación del Sistema
Verifica que todos los componentes estén configurados correctamente
"""
import sys
import os
from datetime import datetime

# Colores para terminal
class Colors:
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.BLUE}{'='*60}{Colors.ENDC}")
    print(f"{Colors.BOLD}{text}{Colors.ENDC}")
    print(f"{Colors.BLUE}{'='*60}{Colors.ENDC}\n")

def print_success(text):
    print(f"{Colors.GREEN}✓ {text}{Colors.ENDC}")

def print_error(text):
    print(f"{Colors.RED}✗ {text}{Colors.ENDC}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠ {text}{Colors.ENDC}")

def print_info(text):
    print(f"{Colors.BLUE}ℹ {text}{Colors.ENDC}")

def check_python_version():
    """Verifica la versión de Python"""
    print_header("Verificando Python")
    
    version = sys.version_info
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    
    if version.major >= 3 and version.minor >= 8:
        print_success(f"Python {version_str} (Requerido: 3.8+)")
        return True
    else:
        print_error(f"Python {version_str} (Requerido: 3.8+)")
        return False

def check_dependencies():
    """Verifica las dependencias instaladas"""
    print_header("Verificando Dependencias de Python")
    
    required_packages = {
        'requests': 'requests',
        'pandas': 'pandas',
        'numpy': 'numpy',
        'psycopg2': 'psycopg2',
        'streamlit': 'streamlit',
        'plotly': 'plotly'
    }
    
    all_installed = True
    
    for package_name, import_name in required_packages.items():
        try:
            __import__(import_name)
            print_success(f"{package_name} instalado")
        except ImportError:
            print_error(f"{package_name} NO instalado")
            all_installed = False
    
    return all_installed

def check_file_structure():
    """Verifica la estructura de archivos del proyecto"""
    print_header("Verificando Estructura de Archivos")
    
    required_files = [
        'main_etl.py',
        'requirements.txt',
        'docker-compose.yml',
        'Dockerfile.etl',
        'Dockerfile.dashboard',
        'database/schema.sql',
        'scripts/extract.py',
        'scripts/transform.py',
        'scripts/load.py',
        'dashboard/app.py'
    ]
    
    required_dirs = [
        'data',
        'data/raw',
        'data/processed',
        'scripts',
        'dashboard',
        'database',
        'docs'
    ]
    
    all_exist = True
    
    # Verificar archivos
    for file_path in required_files:
        if os.path.exists(file_path):
            print_success(f"Archivo: {file_path}")
        else:
            print_error(f"Archivo faltante: {file_path}")
            all_exist = False
    
    # Verificar directorios
    for dir_path in required_dirs:
        if os.path.isdir(dir_path):
            print_success(f"Directorio: {dir_path}/")
        else:
            print_error(f"Directorio faltante: {dir_path}/")
            all_exist = False
    
    return all_exist

def check_env_file():
    """Verifica el archivo de variables de entorno"""
    print_header("Verificando Variables de Entorno")
    
    if os.path.exists('.env'):
        print_success("Archivo .env existe")
        
        # Leer y verificar variables clave
        with open('.env', 'r') as f:
            content = f.read()
            
        required_vars = ['DB_HOST', 'DB_PORT', 'DB_NAME', 'DB_USER', 'DB_PASSWORD']
        missing_vars = []
        
        for var in required_vars:
            if var in content:
                print_success(f"Variable {var} definida")
            else:
                print_warning(f"Variable {var} no encontrada")
                missing_vars.append(var)
        
        return len(missing_vars) == 0
    else:
        print_warning("Archivo .env no existe")
        print_info("Copia .env.example a .env y configura las variables")
        return False

def check_docker():
    """Verifica que Docker esté disponible"""
    print_header("Verificando Docker")
    
    import subprocess
    
    try:
        # Verificar Docker
        result = subprocess.run(
            ['docker', '--version'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print_success(f"Docker: {result.stdout.strip()}")
        else:
            print_error("Docker no está disponible")
            return False
        
        # Verificar Docker Compose
        result = subprocess.run(
            ['docker-compose', '--version'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print_success(f"Docker Compose: {result.stdout.strip()}")
            return True
        else:
            print_error("Docker Compose no está disponible")
            return False
            
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print_error("Docker no está instalado o no está en el PATH")
        return False

def check_database_connection():
    """Verifica la conexión a la base de datos"""
    print_header("Verificando Conexión a Base de Datos")
    
    try:
        import psycopg2
        from dotenv import load_dotenv
        
        load_dotenv()
        
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            port=int(os.getenv('DB_PORT', 5432)),
            database=os.getenv('DB_NAME', 'crypto_db'),
            user=os.getenv('DB_USER', 'postgres'),
            password=os.getenv('DB_PASSWORD', 'postgres'),
            connect_timeout=5
        )
        
        cursor = conn.cursor()
        cursor.execute('SELECT version();')
        version = cursor.fetchone()[0]
        
        print_success(f"Conexión exitosa a PostgreSQL")
        print_info(f"Versión: {version.split(',')[0]}")
        
        cursor.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print_error(f"No se pudo conectar a la base de datos: {e}")
        print_info("Asegúrate de que PostgreSQL esté corriendo")
        print_info("O inicia los servicios con: docker-compose up -d")
        return False

def main():
    """Función principal"""
    print(f"\n{Colors.BOLD}Sistema de Monitoreo de Criptomonedas{Colors.ENDC}")
    print(f"{Colors.BOLD}Verificación del Sistema{Colors.ENDC}")
    print(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    results = {
        'Python': check_python_version(),
        'Dependencias': check_dependencies(),
        'Estructura': check_file_structure(),
        'Variables de Entorno': check_env_file(),
        'Docker': check_docker(),
    }
    
    # Verificar BD solo si las dependencias están OK
    if results['Dependencias']:
        results['Base de Datos'] = check_database_connection()
    else:
        print_warning("\nOmitiendo verificación de BD (instala dependencias primero)")
    
    # Resumen final
    print_header("Resumen de Verificación")
    
    all_passed = True
    for component, passed in results.items():
        if passed:
            print_success(f"{component}: OK")
        else:
            print_error(f"{component}: FALLÓ")
            all_passed = False
    
    print()
    
    if all_passed:
        print_success("✓ Todas las verificaciones pasaron exitosamente!")
        print_info("\nPuedes iniciar el sistema con:")
        print_info("  docker-compose up -d")
        print_info("  python main_etl.py")
        return 0
    else:
        print_error("✗ Algunas verificaciones fallaron")
        print_info("\nPasos sugeridos:")
        print_info("1. Instala las dependencias: pip install -r requirements.txt")
        print_info("2. Copia .env.example a .env y configura las variables")
        print_info("3. Inicia Docker: docker-compose up -d")
        return 1

if __name__ == "__main__":
    sys.exit(main())
