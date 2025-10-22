from fastapi.middleware.cors import CORSMiddleware

def setup_cors(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:5173", 
            #"exp://192.168.1.6:8081",
            #"http://192.168.1.6",
            #"http://192.168.1.6:8081"
            ], # Lista de dominios permitidos
        allow_credentials=True, # Permitir envío de cookies/tokens
        allow_methods=["*"], # Permitir todos los métodos HTTP (GET, POST, etc.)
        allow_headers=["*"], # Permitir todas las cabeceras
    )
