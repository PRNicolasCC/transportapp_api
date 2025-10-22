from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from config.database.connection import get_db

from config.classes.Solicitud import Solicitud
from schemas.solicitudes import SolicitudRead

router = APIRouter(prefix="/solicitudes",
                tags=["solicitudes"],)

@router.get("/",
        description="Vista de Solicitudes")
async def index(db: Session = Depends(get_db)):
    return Solicitud.show_all(db)

@router.get("/coordenates/{id}",
        description="Obtener coordenadas de una solicitud por ID",)
async def get_coordenates(id: int, db: Session = Depends(get_db)):
    return Solicitud.get_coordenates(db, id)