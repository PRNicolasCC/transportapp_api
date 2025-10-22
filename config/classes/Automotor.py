from config.database.connection import get_db
from config.database.models import AutomotorDB

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from typing import Optional

class Automotor:
    # 1. El constructor debe recibir la sesión de la BD.
    def __init__(self, db: Session = get_db):
        self.db = db

    # Los métodos estáticos reciben la sesión de la BD como paramétro desde su invocación.
    @staticmethod
    def show_all(db: Session) -> list[AutomotorDB]:
        # Aquí, FastAPI llama a next(get_db()) e inyecta la sesión real 'db' en el argumento 'db'
        vehiculos: list[AutomotorDB] = db.query(AutomotorDB).all()
        return vehiculos
    
    @staticmethod
    def show_one(db: Session, placa: str) -> Optional[AutomotorDB]:
        vehiculo: Optional[AutomotorDB] = db.query(AutomotorDB).filter(AutomotorDB.placa == placa).first()
        if not vehiculo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No se encontró un vehículo con la placa {placa}"
            )
        return vehiculo

    @staticmethod
    def insert_one(db: Session, data: dict) -> Optional[AutomotorDB]:
        nuevo_vehiculo: Optional[AutomotorDB] = AutomotorDB(
            placa = data.placa,
            interno = data.interno,
            #estado = data.estado,
            marca = data.marca,
            modelo = data.modelo,
            #tipo = data.tipo,
            capacidad = data.capacidad,
            codigo_motor = data.codigo_motor,
            codigo_chasis = data.codigo_chasis,
            #fecha_ingreso = data.fecha_ingreso,
            #fecha_salida = data.fecha_salida,
            nit_propietario = data.nit_propietario,
            tipo_combustible = data.tipo_combustible,
            kilometraje = data.kilometraje,
            cilindraje = data.cilindraje,
        )

        try:
            db.add(nuevo_vehiculo)
            db.commit()
            db.refresh(nuevo_vehiculo)
            return nuevo_vehiculo
        except IntegrityError:
            db.rollback()  # Revierte la transacción si ocurre un error
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Esta placa ya está registrada. Por favor intente ingresar otra."
            )
        
    @staticmethod
    def update(db: Session, data: dict) -> Optional[AutomotorDB]:
        #automotor_existente: AutomotorDB = db.query(AutomotorDB).filter(AutomotorDB.placa == data.placa).first()
        automotor_existente: Optional[AutomotorDB] = Automotor.show_one(db, data.placa)

        automotor_existente.placa = data.placa
        automotor_existente.interno = data.interno
        automotor_existente.marca = data.marca
        automotor_existente.modelo = data.modelo
        automotor_existente.capacidad = data.capacidad
        automotor_existente.codigo_motor = data.codigo_motor
        automotor_existente.codigo_chasis = data.codigo_chasis
        automotor_existente.nit_propietario = data.nit_propietario
        automotor_existente.tipo_combustible = data.tipo_combustible
        automotor_existente.kilometraje = data.kilometraje
        automotor_existente.cilindraje = data.cilindraje
        automotor_existente.estado = data.estado
        db.commit()  # Guarda los cambios
        db.refresh(automotor_existente)  # Refresca el objeto actualizado

        return automotor_existente
    
    def delete(db: Session, placa: str) -> str | Optional[AutomotorDB]:
        automotor_existente: Optional[AutomotorDB] = Automotor.show_one(db, placa)
        
        db.delete(automotor_existente)
        db.commit()
        return {"mensaje": f"Vehículo con placa {placa} eliminado correctamente."}