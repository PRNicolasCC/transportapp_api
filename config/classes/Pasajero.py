from fastapi import  Form
from fastapi.responses import Response
from twilio.twiml.messaging_response import MessagingResponse
from typing import Optional
from sqlalchemy.orm import Session
from config.database.connection import get_db
from geoalchemy2 import WKTElement

from config.classes.Solicitud import Solicitud

class Pasajero:
    def __init__(self, db: Session):
        self.db = db

    @staticmethod
    def whatsapp_webhook(
        Body: Optional[str] = Form(None),
        From: Optional[str] = Form(None),
        Latitude: Optional[str] = Form(None),
        Longitude: Optional[str] = Form(None),
        session_data: dict = {},  # Simula el estado de la conversación
        db: Session = ''
    ) -> Response:
        """
        Función principal que maneja los mensajes entrantes de WhatsApp a través de Twilio y almacena la información de cada solicitud.
        """

        # Diccionario para simular el estado de la conversación (para solicitar la ubicación una vez)
        # En una aplicación real, esto se manejaría con una base de datos (Ej: Redis, SQL)
        #session_data = {}

        # 1. Obtener el cuerpo del mensaje y el número del remitente
        incoming_msg = Body.lower() if Body else ''
        from_number = From if From else ''

        # 2. Obtener datos de Latitud y Longitud, si están presentes
        # Twilio envía la ubicación en campos separados cuando el usuario la comparte.
        latitude = Latitude
        longitude = Longitude

        # Inicializa el objeto de respuesta de Twilio
        resp = MessagingResponse()
        
        # 3. Lógica del Chatbot
        
        if latitude and longitude:
            # **A. EL USUARIO ENVIÓ LA UBICACIÓN**
            # Se ha recibido la ubicación, se puede procesar la información.
            
            # Guardar la ubicación o realizar una acción.
            #print(f"✅ UBICACIÓN RECIBIDA de {from_number}: Latitud={latitude}, Longitud={longitude}")
            
            # Responde al usuario
            response_message = (
                f"¡Gracias! He recibido tu ubicación.\n"
                #f"📍 Coordenadas:\nLatitud: {latitude}\nLongitud: {longitude}\n\n"
                f"Ahora, por favor, dime: ¿Cuál es tu nombre completo?"
            )
            resp.message(response_message)
            
            # Actualizar el estado de la sesión (para el siguiente paso de recolección de datos)
            session_data[from_number] = 'waiting_for_name'

            session_data['latitude'] = latitude
            session_data['longitude'] = longitude

        elif from_number not in session_data:
            # **B. PRIMERA INTERACCIÓN (Saludo o Solicitud Inicial)**
            # Pide al usuario que comparta su ubicación.
            
            response_message = (
                "👋 ¡Hola! Soy tu asistente para la recolección de datos de ubicación.\n"
                "Para empezar, por favor, **envíame tu ubicación en tiempo real** o **fija** "
                "tocando el clip/adjunto y seleccionando 'Ubicación'."
            )
            resp.message(response_message)
            
            # Establece el estado para saber que ya se ha pedido la ubicación
            session_data[from_number] = 'waiting_for_location'
            
        elif session_data.get(from_number) == 'waiting_for_location':
            # **C. EL USUARIO AÚN NO HA ENVIADO LA UBICACIÓN**
            # Si el usuario envía texto en lugar de la ubicación.
            
            response_message = (
                "⚠️ Por favor, recuerda **enviarme tu ubicación** (no solo texto). "
                "Busca el icono de adjuntar y selecciona 'Ubicación'. ¡Gracias!"
            )
            resp.message(response_message)
            
        elif session_data.get(from_number) == 'waiting_for_name':
            # **D. RECOLECCIÓN DE OTROS DATOS (Ejemplo de continuación)**
            # Procesa el nombre después de la ubicación.
            
            name = ''
            splitted_name = incoming_msg.split()
            for i in range(len(splitted_name)):
                splitted_name[i] = splitted_name[i].capitalize()
                name += splitted_name[i] + ' '
            #name = incoming_msg.capitalize()
            
            response_message = (
                f"¡Genial, {name}! Tus datos han sido registrados.\n"
                f"Puedes empezar una nueva conversación cuando quieras."
            )
            resp.message(response_message)

            data = {
                "nombre_pasajero": name,
                "telefono": from_number,
                #"ubicacion": WKTElement(f'POINT({session_data.get('longitude')} {session_data.get('latitude')}', srid=4326)
                #"ubicacion": WKTElement(f'POINT(-74.357200622559 4.3394875526428', srid=4326)
                "longitud": session_data.get('longitude'),
                "latitud": session_data.get('latitude'),
            }
            result_solicitud = Solicitud.insert_one(db, data)
            
            # Finaliza la sesión
            del session_data[from_number]
            
        else:
            # **E. OTRO ESTADO NO RECONOCIDO**
            resp.message("Algo salió mal. Por favor, reinicia la conversación.")
            if from_number in session_data:
                del session_data[from_number]

        # 4. Devolver la respuesta TwiML a Twilio
        return Response(content=str(resp), media_type="application/xml")