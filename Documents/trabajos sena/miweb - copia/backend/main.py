from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime
import uvicorn
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(
    title="Portfolio API",
    description="API REST para gestionar servicios, proyectos y contacto de un portafolio profesional",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Service(BaseModel):
    id: int
    title: str
    description: str
    icon: Optional[str] = None
    technologies: List[str]

class Project(BaseModel):
    id: int
    title: str
    description: str
    image: Optional[str] = None
    technologies: List[str]
    category: str
    link: Optional[str] = None
    github: Optional[str] = None

class ContactForm(BaseModel):
    name: str
    phone: str
    email: Optional[str] = None
    service: str
    message: str

services_db = [
    # Software
    Service(id=1, title="Software a la Medida", description="Sistemas únicos diseñados para resolver los desafíos operativos de tu negocio.", icon="code", technologies=["Custom"]),
    Service(id=2, title="Automatización (RPA)", description="Bots inteligentes que ejecutan tareas repetitivas con total precisión.", icon="bot", technologies=["RPA"]),
    Service(id=3, title="Integración de APIs", description="Conectamos todas tus herramientas en un ecosistema digital unificado.", icon="link", technologies=["API"]),
    Service(id=4, title="Cloud y Gestión de Datos", description="Almacenamiento seguro y acceso ágil a tu información desde cualquier lugar.", icon="cloud", technologies=["Cloud"]),
    
    # Infrastructure
    Service(id=5, title="Servidores", description="Instalación y configuración de servidores físicos y virtuales de alto rendimiento.", icon="server", technologies=["IT"]),
    Service(id=6, title="Cableado Estructurado", description="Diseño e implementación de redes robustas para una conectividad sin fallos.", icon="network", technologies=["IT"]),
    Service(id=7, title="Cámaras de Seguridad", description="Sistemas de videovigilancia avanzados para proteger tus activos físicos.", icon="camera", technologies=["Security"]),
    Service(id=8, title="Mantenimiento Técnico", description="Mantenimiento preventivo y correctivo para equipos de cómputo y periféricos.", icon="wrench", technologies=["Hardware"]),
    Service(id=9, title="Venta de Equipos", description="Suministro de hardware nuevo y usado con garantía y respaldo técnico.", icon="shopping-bag", technologies=["Hardware"]),
    Service(id=10, title="Ciberseguridad", description="Blindaje digital y respaldo de información crítica contra amenazas.", icon="shield-check", technologies=["Security"])
]

projects_db = [
    Project(
        id=1,
        title="ERP de Gestión Industrial",
        description="Sistema completo de control de inventarios, producción y nómina para una fábrica textil.",
        image="https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=800&h=500&fit=crop",
        technologies=["Python", "FastAPI", "React", "PostgreSQL"],
        category="Software",
        link="https://erp-textil.assiagroup.com"
    ),
    Project(
        id=2,
        title="Infraestructura de Red - Hotel Sucre",
        description="Implementación total de cableado estructurado, servidores y Wi-Fi de alta densidad.",
        image="https://images.unsplash.com/photo-1558494949-ef010cbdcc51?w=800&h=500&fit=crop",
        technologies=["Cisco", "Ubiquiti", "Windows Server"],
        category="Infraestructura",
        link="https://hotel-sucre.assiagroup.com"
    ),
    Project(
        id=3,
        title="Seguridad Inteligente - Centro Comercial",
        description="Sistema de videovigilancia IP con reconocimiento facial y monitoreo remoto 24/7.",
        image="https://images.unsplash.com/photo-1557597774-9d273605dfa9?w=800&h=500&fit=crop",
        technologies=["Dahua", "Hikvision", "NVR Cloud"],
        category="Seguridad",
        link="https://seguridad-cc.assiagroup.com"
    ),
    Project(
        id=4,
        title="App Móvil Inventarios",
        description="Control de stock en tiempo real desde dispositivos móviles con escaneo de QR.",
        image="https://images.unsplash.com/photo-1512428559087-560fa5ceab42?w=800&h=500&fit=crop",
        technologies=["React Native", "Firebase"],
        category="Software",
        link="#"
    ),
    Project(
        id=5,
        title="Data Center Corporativo",
        description="Montaje de servidores de alto rendimiento y sistemas de respaldo energético.",
        image="https://images.unsplash.com/photo-1558494949-ef010cbdcc51?w=800&h=500&fit=crop",
        technologies=["Dell", "APC", "Linux"],
        category="Infraestructura",
        link="#"
    ),
    Project(
        id=6,
        title="Control Biométrico",
        description="Acceso mediante huella y reconocimiento facial para oficinas de alto nivel.",
        image="https://images.unsplash.com/photo-1504328345606-18bbc8c9d7d1?w=800&h=500&fit=crop",
        technologies=["ZKTeco", "BioStar"],
        category="Seguridad",
        link="#"
    )
]

@app.get("/")
async def root():
    return {
        "message": "Portfolio API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/services", response_model=List[Service])
async def get_services():
    return services_db

@app.get("/services/{service_id}", response_model=Service)
async def get_service(service_id: int):
    service = next((s for s in services_db if s.id == service_id), None)
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    return service

@app.get("/projects", response_model=List[Project])
async def get_projects(category: Optional[str] = None):
    if category:
        filtered = [p for p in projects_db if p.category.lower() == category.lower()]
        return filtered
    return projects_db

@app.get("/projects/{project_id}", response_model=Project)
async def get_project(project_id: int):
    project = next((p for p in projects_db if p.id == project_id), None)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@app.post("/contact", status_code=201)
async def submit_contact(form: ContactForm):
    return {
        "message": "Solicitud de cotización recibida con éxito",
        "data": {
            "name": form.name,
            "phone": form.phone,
            "service": form.service,
            "received_at": datetime.now().isoformat()
        }
    }

@app.exception_handler(404)
async def not_found_handler(request, exc):
    return {"error": "Resource not found", "status_code": 404}

@app.exception_handler(500)
async def server_error_handler(request, exc):
    return {"error": "Internal server error", "status_code": 500}

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

