from fastapi import APIRouter, HTTPException
from app.api.schemas import DesignInput
from app.crew.crew_runner import run_crew
from app.blender.generate_model import generate_3d_model_file
import uuid

router = APIRouter()

@router.post("/generate-design")
def generate_design(data: DesignInput):
    try:
        # 1. Ejecuta el sistema Multi-Agente (CrewAI)
        # Convertimos el input de Pydantic a dict
        inputs = data.dict()
        result = run_crew(inputs)

        # 2. Extraer datos específicos del modelo de casa
        house_data = result.get("house_model")
        
        model_url = None
        
        if house_data and "layout" in house_data:
            # 3. Generar nombre único para evitar problemas de caché en el navegador
            filename = f"house_{uuid.uuid4().hex[:8]}.glb"
            
            # 4. Generar el modelo 3D usando Blender
            # Pasamos house_data que contiene "layout", "floors", etc.
            model_url = generate_3d_model_file(house_data, output_filename=filename)
        else:
            print("⚠️ No se encontraron datos válidos de 'house_model' para generar el 3D")

        # 5. Retornar respuesta
        return {
            "status": "success",
            "data": result,     # JSON completo con presupuesto y layout
            "model_url": model_url  # URL relativa ej: "/assets/models/house_1234.glb"
        }

    except Exception as e:
        print(f"Error en endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))