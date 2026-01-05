import subprocess
import json
import os
from pathlib import Path

BLENDER_EXECUTABLE = r"C:\Program Files\Blender Foundation\Blender 4.3\blender.exe"

def generate_3d_model_file(json_data: dict, output_filename: str = "house.glb"):
    # Asumiendo que ejecutas uvicorn desde la raíz (PROYECTOCREW)
    base_dir = Path(os.getcwd())
    
    # --- CORRECCIÓN DE RUTAS ---
    # Antes: base_dir / "app" / "assets" ...
    # Ahora: base_dir / "assets" ... (directamente en la raíz)
    
    temp_json_path = base_dir / "assets" / "json" / "temp_model_data.json"
    
    # El script de blender SÍ está dentro de app/blender
    script_path = base_dir / "app" / "blender" / "blender_script.py"
    
    output_path = base_dir / "assets" / "models" / output_filename

    # Crear carpetas si no existen
    temp_json_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # 1. Guardar JSON temporal
    with open(temp_json_path, "w") as f:
        json.dump(json_data, f)

    # 2. Ejecutar Blender
    cmd = [
        BLENDER_EXECUTABLE,
        "--background",
        "--python", str(script_path),
        "--",
        str(temp_json_path),
        str(output_path)
    ]

    print(f"🔨 Generando modelo en: {output_path}")
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print("❌ Error de Blender:", result.stderr)
            return None
            
        print("✅ Blender finalizado.")
        
        # Retornamos la URL relativa para el frontend.
        # Como montamos "/assets" apuntando a la carpeta raíz "assets", esto es correcto:
        return f"/assets/models/{output_filename}"
        
    except Exception as e:
        print(f"❌ Error ejecutando subprocess: {e}")
        return None