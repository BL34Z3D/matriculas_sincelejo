# Portafolio Profesional - Arquitectura Desacoplada

Proyecto de portafolio profesional con frontend en Astro y backend en FastAPI.

## Estructura del Proyecto

```
miweb/
├── backend/
│   ├── main.py          # API FastAPI
│   ├── requirements.txt # Dependencias Python
│   └── .env             # Variables de entorno backend
└── frontend/
    ├── src/
    │   ├── components/  # Componentes Astro
    │   ├── layouts/     # Layouts base
    │   ├── pages/       # Páginas
    │   └── styles/      # Estilos globales
    ├── public/          # Archivos públicos
    ├── package.json     # Dependencias npm
    ├── astro.config.mjs # Configuración Astro
    ├── tailwind.config.mjs # Configuración Tailwind
    └── .env             # Variables de entorno frontend
```

## Requisitos

- Python 3.9+
- Node.js 18+
- npm o yarn

## Ejecutar Backend (FastAPI)

1. Navega a la carpeta backend:
```bash
cd backend
```

2. Crea un entorno virtual:
```bash
python -m venv venv
```

3. Activa el entorno virtual:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. Instala dependencias:
```bash
pip install -r requirements.txt
```

5. Ejecuta el servidor:
```bash
python main.py
```

El backend estará disponible en: http://localhost:8000  
Documentación API: http://localhost:8000/docs

## Ejecutar Frontend (Astro)

1. Navega a la carpeta frontend:
```bash
cd frontend
```

2. Instala dependencias:
```bash
npm install
```

3. Ejecuta el servidor de desarrollo:
```bash
npm run dev
```

El frontend estará disponible en: http://localhost:4321

4. Generar build de producción:
```bash
npm run build
```

## Variables de Entorno

### Backend (backend/.env)
```
PORT=8000
```

### Frontend (frontend/.env)
```
PUBLIC_API_URL=http://localhost:8000
```

## Características Principales

- **Arquitectura desacoplada**: Frontend y backend independientes
- **SSG con Astro**: Generación estática para SEO óptimo
- **FastAPI**: API REST rápida y moderna
- **Tailwind CSS**: Estilos modernos y responsive
- **Manejo de errores global**: Backend robusto
- **Formulario de contacto**: Integración con API
- **Página 404 personalizada**

## Endpoints API

- `GET /` - Información de la API
- `GET /services` - Obtener servicios
- `GET /services/{id}` - Obtener servicio por ID
- `GET /projects` - Obtener proyectos (con filtro por categoría)
- `GET /projects/{id}` - Obtener proyecto por ID
- `POST /contact` - Enviar formulario de contacto
