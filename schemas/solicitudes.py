from pydantic import BaseModel, Field
from typing import Optional
from pydantic_sqlalchemy import sqlalchemy_to_pydantic

class SolicitudRead(BaseModel):
    id: int
    nombre_pasajero: str
    telefono: str