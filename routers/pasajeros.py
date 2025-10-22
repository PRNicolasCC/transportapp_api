from fastapi import APIRouter, Depends, HTTPException, status, Form
from fastapi.responses import Response
from typing import Optional

from sqlalchemy.orm import Session
from config.database.connection import get_db

from config.classes.Pasajero import Pasajero
#from schemas.automotor import AutomotorCreate, AutomotorUpdate

router = APIRouter(prefix="/pasajeros",
                tags=["pasajeros"],)

session_data = {} # Simula el estado de la conversación

@router.post("/whatsapp",
        description="Vista de Automotor")
async def whatsapp(
    Body: Optional[str] = Form(None),
    From: Optional[str] = Form(None),
    Latitude: Optional[str] = Form(None),
    Longitude: Optional[str] = Form(None),
    db: Session = Depends(get_db),
) -> Response:
    return Pasajero.whatsapp_webhook(Body, From, Latitude, Longitude, session_data=session_data, db=db)