from pydantic import BaseModel, Field
from typing import Optional
from pydantic_sqlalchemy import sqlalchemy_to_pydantic # Útil para FastAPI/SQLAlchemy

# 1. Modelo Base para la entrada de datos
class AutomotorBase(BaseModel):
    placa: str = Field(..., description="Placa del vehículo", min_length=6, max_length=6)
    interno: int = Field(..., description="Número interno de identificación del vehículo", ge=3) # ge hace referencia a min_length para los enteros
    marca: str = Field(..., description="Marca del vehículo")
    modelo: int = Field(..., description="Modelo del vehículo")
    capacidad: int = Field(..., description="Capacidad de pasajeros del vehículo")
    nit_propietario: int = Field(..., description="Número de NIT del propietario del vehículo")
    codigo_motor: str = Field(..., description="Número del motor")
    codigo_chasis: str = Field(..., description="Número del chasis")
    cilindraje: int = Field(..., description="Cilindraje del motor")
    tipo_combustible: str = Field(..., description="Número del motor")
    kilometraje: int = Field(..., description="Número del motor")

# 2. Modelo de Creación (hereda de Base)
class AutomotorCreate(AutomotorBase):
    pass

# 3. Modelo de Lectura/Respuesta (incluye el ID de la base de datos)
class AutomotorRead(AutomotorBase):
    id: int # El ID de la DB
    
    class Config:
        # Configuración para permitir que Pydantic maneje objetos de SQLAlchemy (ORM)
        from_attributes = True 
        
# 4. Modelo de Actualización (todos los campos son opcionales)
class AutomotorUpdate(AutomotorBase):
    estado: str = Field(..., description="Estado del vehículo")