import json
from pathlib import Path
from project_3d_house_model_generator___multi_agent_architecture_system.crew import (
    Project3dHouseModelGeneratorMultiAgentArchitectureSystemCrew
)

# Rutas opcionales para guardar resultados
HOUSE_MODEL_JSON = Path("assets/json/house_model.json")
BUDGET_JSON = Path("assets/json/construction_budget.json")

def _extract_data(task_output):
    """Función auxiliar para extraer datos de forma segura"""
    # 1. Intenta sacar el objeto Pydantic
    if hasattr(task_output, 'pydantic') and task_output.pydantic:
        return task_output.pydantic.dict()
    
    # 2. Intenta sacar el diccionario JSON directo (CrewAI a veces lo guarda aquí)
    if hasattr(task_output, 'json_dict') and task_output.json_dict:
        return task_output.json_dict

    # 3. Intenta parsear el texto raw manualmente (último recurso)
    try:
        raw_clean = task_output.raw.replace("```json", "").replace("```", "").strip()
        return json.loads(raw_clean)
    except Exception:
        print(f"⚠️ No se pudo extraer JSON de la tarea: {task_output.name}")
        return None

def run_crew(inputs: dict) -> dict:
    crew_instance = Project3dHouseModelGeneratorMultiAgentArchitectureSystemCrew()
    # kickoff devuelve el estado final, pero tasks_output tiene el historial
    result = crew_instance.crew().kickoff(inputs=inputs)

    house_model = None
    budget = None

    # Recorremos los outputs de cada task
    for task_output in result.tasks_output:
        print(f"Procesando salida de tarea: {task_output.name}") # Debug log

        # 🔹 MODELO 3D
        if task_output.name == "generate_3d_house_model":
            house_model = _extract_data(task_output)

        # 🔹 PRESUPUESTO
        if task_output.name == "calculate_total_construction_budget":
            budget = _extract_data(task_output)

    # Validaciones de seguridad con mensajes claros
    if house_model is None:
        # Intenta continuar si falta algo, o lanza error según tu lógica de negocio
        print("⚠️ Advertencia: No se generó el modelo 3D correctamente.")
        house_model = {"error": "Modelo no generado"}

    if budget is None:
        print("⚠️ Advertencia: No se generó el presupuesto.")
        budget = {"error": "Presupuesto no generado"}

    # Guardar a disco (opcional)
    try:
        HOUSE_MODEL_JSON.parent.mkdir(parents=True, exist_ok=True)
        with open(HOUSE_MODEL_JSON, "w", encoding="utf-8") as f:
            json.dump(house_model, f, indent=2, ensure_ascii=False)
        
        with open(BUDGET_JSON, "w", encoding="utf-8") as f:
            json.dump(budget, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Error guardando archivos: {e}")

    # 🔥 RESPUESTA FINAL PARA FASTAPI
    return {
        "house_model": house_model,
        "construction_budget": budget
    }