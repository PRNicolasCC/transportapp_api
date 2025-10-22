from fastapi import HTTPException, status
from typing import Optional
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from config.database.connection import get_db

from config.database.models import SolicitudDB
from schemas.solicitudes import SolicitudRead

class Solicitud:
    def __init__(self, db: Session):
        self.db = db

    @staticmethod
    def show_all(db: Session) -> list[SolicitudRead]:
        solicitudes: list[SolicitudRead] = db.execute(select(SolicitudDB.id, SolicitudDB.nombre_pasajero, SolicitudDB.telefono)).all()
        return solicitudes
    
    @staticmethod
    def get_coordenates(db: Session, id: int) -> Optional[SolicitudDB]:
        solicitud: Optional[SolicitudDB] = db.execute(select(SolicitudDB.latitud, SolicitudDB.longitud).where(SolicitudDB.id == id)).first()
        if not solicitud:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No se encontró una solicitud con el ID {id}"
            )
        return solicitud

    @staticmethod
    def insert_one(db: Session, data: dict = {}) -> Optional[SolicitudDB]:
        nueva_solicitud: Optional[SolicitudDB] = SolicitudDB(
            nombre_pasajero = data.get("nombre_pasajero"),
            telefono = data.get("telefono"),
            #ubicacion = data.get("ubicacion")
            longitud = data.get("longitud"),
            latitud = data.get("latitud"),
        )

        try:
            db.add(nueva_solicitud)
            db.commit()
            db.refresh(nueva_solicitud)
            return nueva_solicitud
        except IntegrityError:
            db.rollback()  # Revierte la transacción si ocurre un error
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Esta placa ya está registrada. Por favor intente ingresar otra."
            )