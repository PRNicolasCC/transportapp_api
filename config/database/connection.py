from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv #Función para obtener valores del archivo .env del sistema

# ----------------------------------------------------------------------
# URL de la base de datos
# ----------------------------------------------------------------------
load_dotenv()
DATABASE_URL = os.environ.get("DB_URL")

# 1. Creación del motor de la base de datos
# El 'pool_pre_ping=True' ayuda a mantener viva la conexión.
engine = create_engine(
    DATABASE_URL, 
    pool_pre_ping=True,
)

# 2. Creación de la clase base para los modelos declarativos
# Todos nuestros modelos de tabla (SQLAlchemy) heredarán de esta clase.
Base = declarative_base()

# 3. Creación de una Sesión de base de datos
# Esta clase se usará para crear sesiones de base de datos que manejen las transacciones.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ----------------------------------------------------------------------
# Función de dependencia para FastAPI (Manejo de Sesión)
# ----------------------------------------------------------------------

def get_db():
    """
    Función de utilidad (generador) para obtener una sesión de base de datos.
    Se usa como dependencia en los endpoints de FastAPI.
    Asegura que la sesión se cierre después de cada solicitud.
    """
    db = SessionLocal()
    try:
        # Cuando se retorna un campo con yield, se refiere a un objeto GENERADOR que requiere ser iterado para producir el valor deseado
        yield db
    finally:
        db.close()