from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse # <-- Importar esto
from app.api.routes import router
import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Ajuste de path
sys.path.append(str(Path(__file__).resolve().parents[1] / "project_3d_house_model_generator___multi_agent_architecture_system" / "src"))

app = FastAPI(title="3D House Generator API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. Configurar rutas base
base_path = Path(__file__).resolve().parent.parent
assets_path = base_path / "assets"
frontend_path = base_path / "frontend" / "three" # Ruta a tu carpeta three

# Crear directorios si no existen
assets_path.mkdir(exist_ok=True)

# 2. Montar Assets (Modelos GLB)
app.mount("/assets", StaticFiles(directory=str(assets_path)), name="assets")

# 3. Montar Frontend (Archivos JS y CSS)
app.mount("/static", StaticFiles(directory=str(frontend_path)), name="static")

app.include_router(router)

# 4. Ruta Raíz: Servir el index.html
@app.get("/")
async def read_index():
    return FileResponse(frontend_path / "index.html")