from fastapi import APIRouter, Depends, HTTPException, status
#from schemas.automotor import EmpleadoResponse, EmpleadoCreate, EmpleadoLogin
#from config.classes.Automotor import Automotor
from sqlalchemy.orm import Session
from config.database.connection import get_db

from config.classes.Automotor import Automotor
from schemas.automotor import AutomotorCreate, AutomotorUpdate

#vehicle = Automotor()

router = APIRouter(prefix="/automotor",
                tags=["automotor"],)

@router.get("/",
        description="Vista de Automotor")
async def index(db: Session = Depends(get_db)):
    return Automotor.show_all(db)

@router.get("/{placa}",
        description="Mostrar un Automotor por placa")
async def show(placa: str, db: Session = Depends(get_db)):
    return Automotor.show_one(db, placa)

@router.post("/",
        description="Vista de Automotor")
async def store(data: AutomotorCreate, db: Session = Depends(get_db)):
    return Automotor.insert_one(db, data)

@router.put("/",
        description="Actualizar datos de Automotor")
async def update(data: AutomotorUpdate, db: Session = Depends(get_db)):
    return Automotor.update(db, data)

@router.delete("/{placa}",
        description="Eliminar un Automotor por placa")
async def delete(placa: str, db: Session = Depends(get_db)):
    return Automotor.delete(db, placa)