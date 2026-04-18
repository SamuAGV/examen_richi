from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from routes import routes, category_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Cursos")

# Configuración CORS - Permitir todos los orígenes
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permitir cualquier origen
    allow_credentials=False,  # Debe ser False cuando allow_origins=["*"]
    allow_methods=["*"],  # Permitir todos los métodos (GET, POST, PUT, DELETE, OPTIONS)
    allow_headers=["*"],  # Permitir todos los headers
)

app.include_router(routes.router, prefix="/api")
app.include_router(category_routes.router, prefix="/api")

@app.get("/")
def root():
    return {"mensaje": "API de Cursos funcionando correctamente"}