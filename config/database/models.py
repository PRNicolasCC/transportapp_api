from enum import unique
from sqlalchemy import Column, Integer, SmallInteger, String, Float, Boolean, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
#from datetime import datetime
from .connection import Base
from geoalchemy2 import Geometry

# ----------------------------------------------------
# Clase Automotor (Tabla 'estados')
# ----------------------------------------------------
class EstadoDB(Base):
    __tablename__ = "estados"

    id = Column(String(1), primary_key=True)
    tipo = Column(String(10), nullable=False)

# ----------------------------------------------------
# Clase Automotor (Tabla 'tipos_combustible')
# ----------------------------------------------------
class TipoCombustibleDB(Base):
    __tablename__ = "tipos_combustible"

    id = Column(String(1), primary_key=True)
    tipo = Column(String(10), nullable=False)

# ----------------------------------------------------
# Clase Automotor (Tabla 'tipos_documento')
# ----------------------------------------------------
class TipoDocumentoDB(Base):
    __tablename__ = "tipos_documento"

    id = Column(String(2), primary_key=True)
    tipo = Column(String(30), nullable=False)

# ----------------------------------------------------
# Clase Automotor (Tabla 'solicitudes')
# ----------------------------------------------------
class SolicitudDB(Base):
    __tablename__ = "solicitudes"

    id = Column(Integer, primary_key=True)
    nombre_pasajero = Column(String(50), nullable=False)
    telefono = Column(String(25), nullable=False)
    latitud = Column(Float, nullable=False)
    longitud = Column(Float, nullable=False)
    """ ubicacion = Column(
        Geometry(
            geometry_type='POINT',  
            srid=4326,              
            spatial_index=False,
        ), 
        nullable=False
    ) """
    fecha_solicitud = Column(DateTime, nullable=False, server_default=func.now())

# ----------------------------------------------------
# Clase Automotor (Tabla 'usuarios')
# ----------------------------------------------------
class UsuarioDB(Base):
    __tablename__ = "usuarios"

    username = Column(String(15), primary_key=True)
    password = Column(String(255), nullable=False)
    nombres = Column(String(50), nullable=False)
    apellidos = Column(String(50), nullable=False)
    estado = Column(String(1), nullable=False, default="A")
    telefono = Column(String(15))
    direccion = Column(String(80))
    email = Column(String(50), unique=True)
# ----------------------------------------------------
# Clase Automotor (Tabla 'automotor')
# ----------------------------------------------------
class AutomotorDB(Base):
    __tablename__ = "automotores"
    
    # Relación con Propietario
    #propietario_id = Column(Integer, ForeignKey("propietarios.id"))
    #propietario = relationship("PropietarioDB", back_populates="vehiculos")

    placa = Column(String(6), primary_key=True) # Las llaves primarias no necesitan índice
    interno = Column(Integer, index=True, nullable=False)
    estado = Column(String(1), nullable=False, default="A")
    marca = Column(String(6))
    modelo = Column(SmallInteger)
    tipo = Column(String(6))
    capacidad = Column(SmallInteger)
    codigo_motor = Column(String(30))
    codigo_chasis = Column(String(30))
    fecha_ingreso = Column(DateTime, nullable=False, server_default=func.now()) # es server_default y no default porque el valor asignado es generado directamente desde el servidor de la BD
    fecha_salida = Column(DateTime)
    nit_propietario = Column(Integer, nullable=False)
    tipo_combustible = Column(String(1))
    kilometraje = Column(Integer)
    cilindraje = Column(Integer)

# ----------------------------------------------------
# Clase Propietario (Tabla 'propietarios')
# ----------------------------------------------------
class PropietarioDB(Base):
    __tablename__ = "propietarios"

    identificacion = Column(Integer, primary_key=True)
    nombres = Column(String(50), nullable=False)
    apellidos = Column(String(50), nullable=False)
    estado = Column(String(1), nullable=False, default="A")
    telefono = Column(String(15), index=True)
    direccion = Column(String(80))
    email = Column(String(50), unique=True, index=True)
    fecha_nacimiento = Column(DateTime)
    tipo_documento = Column(String(2), nullable=False)
    
    # Relación para ver vehículos asociados
    #vehiculos = relationship("AutomotorDB", back_populates="propietario")

# ----------------------------------------------------
# Clase Ruta (Tabla 'rutas')
# ----------------------------------------------------
class RutaDB(Base):
    __tablename__ = "rutas"
    
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), unique=True, nullable=False)
    estado = Column(String(1), nullable=False, default="A")
    origen = Column(String(100), nullable=False)
    destino = Column(String(100), nullable=False)
    distancia_km = Column(Float)
    tiempo_estimado_min = Column(Integer)

# ----------------------------------------------------
# Clase Pasajero (Tabla 'pasajeros')
# ----------------------------------------------------
class PasajeroDB(Base):
    __tablename__ = "pasajeros"

    identificacion = Column(Integer, primary_key=True)
    tipo_documento = Column(String(2), nullable=False, default="CC")
    nombre_completo = Column(String(100), nullable=False)
    telefono = Column(String(15), index=True)
    email = Column(String(50), index=True)
    direccion = Column(String(80))

    latitud = Column(Float, nullable=False)
    longitud = Column(Float, nullable=False)
    #ubicacion_geografica = Column(
        #Geometry(
            #geometry_type='POINT',  # Tipo de dato espacial a usar (MySQL 'POINT')
            #srid=4326,              # Sistema de Referencia Espacial (WGS84). En este caso no se usa para crear la estructura de la tabla ya que la versión de MySQL es inferior a la 8.0 y no acepta esta sintaxis para datos espaciales
            #spatial_index=False,     # crea índice espacial sobre una columna geométrica en la BD para acelerar consultas relacionadas a esta columna específica. Es recomendable habilitarlo cuando se use constantemente el filtrado espacial
        #), 
        #nullable=True
    #)

    """ubicacion_geografica = Column(
        Geometry(
            geometry_type='POINT',  # Tipo de dato espacial a usar (MySQL 'POINT')
            srid=4326,              # Sistema de Referencia Espacial (WGS84).
            spatial_index=False,     # crea índice espacial sobre una columna geométrica en la BD para acelerar consultas relacionadas a esta columna específica. Es recomendable habilitarlo cuando se use constantemente el filtrado espacial
        ), 
        nullable=True
    )"""

# ----------------------------------------------------
# Clase Pasajero (Tabla 'conductores')
# ----------------------------------------------------
class ConductorDB(Base):
    __tablename__ = "conductores"

    identificacion = Column(Integer, primary_key=True)
    nombres = Column(String(50), nullable=False)
    apellidos = Column(String(50), nullable=False)
    telefono = Column(String(15), index=True)
    email = Column(String(50), index=True)
    direccion = Column(String(80))
    estado = Column(String(1), nullable=False, default="A")
    fecha_nacimiento = Column(DateTime)
    fecha_ingreso = Column(DateTime, nullable=False, server_default=func.now())
    tipo_documento = Column(String(2), nullable=False)
    salario = Column(Float)


