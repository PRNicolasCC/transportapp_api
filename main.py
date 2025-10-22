from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
#from .config.database import models, connection # Importamos los nuevos módulos de DB
#from .schemas.automotor import Automotor, AutomotorCreate, AutomotorUpdate
#from typing import List

from config.cors import setup_cors

from routers import automotor, pasajeros, solicitudes

app = FastAPI(
    title="TransportApp",
    description="REST API utilizando programación orientada objetos para el desarrollo backend del sistema.",
    version="0.0.1",
)

# Llamada para crear las tablas en la DB. Crea únicamente las tablas que no han sido creadas, si ya fueron creadas las ignora
# NOTA: Ejecutar solo en desarrollo
#models.Base.metadata.create_all(bind=connection.engine) # para este caso no se usa ya que se está usando la herramienta de migración Alembic
# Para correr las migraciones, se modifica la variable target_metadata en el env.py

setup_cors(app)

app.include_router(automotor.router)
app.include_router(pasajeros.router)
app.include_router(solicitudes.router)

@app.get("/")
async def root():
    return "Transportapp: Sistema de gestión de transporte"

