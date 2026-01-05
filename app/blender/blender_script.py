import bpy
import json
import sys
import os

# Obtener argumentos pasados desde la línea de comandos
# argv se ve así: ['blender', '--background', '--python', 'script.py', '--', 'input.json', 'output.glb']
argv = sys.argv
argv = argv[argv.index("--") + 1:]  # Tomar todo después de "--"

json_path = argv[0]
output_path = argv[1]

def create_house_from_json(data):
    # 1. Limpiar la escena por defecto (borrar el cubo inicial)
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()

    rooms = data.get("layout", {}).get("rooms", [])

    # 2. Crear materiales básicos (Opcional)
    mat_wall = bpy.data.materials.new(name="WallMaterial")
    mat_wall.use_nodes = True
    mat_wall.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (0.8, 0.8, 0.8, 1) # Blanco/Gris

    # 3. Iterar sobre las habitaciones
    for room in rooms:
        x = room.get("x", 0)
        y = room.get("y", 0)
        width = room.get("width", 1)
        depth = room.get("depth", 1)
        height = room.get("height", 3)
        floor = room.get("floor", 1)
        
        # Calcular posición Z (Asumiendo altura de piso de 3 metros si no se especifica)
        # Floor 1 = Z 0, Floor 2 = Z 3 (aprox)
        z_base = (floor - 1) * 3 

        # Crear el cubo
        bpy.ops.mesh.primitive_cube_add()
        obj = bpy.context.active_object
        obj.name = room.get("name", "Room")

        # Asignar dimensiones
        obj.dimensions = (width, depth, height)

        # Asignar posición (Blender pone el origen en el centro del cubo, hay que compensar)
        # X: posición inicial + mitad del ancho
        # Y: posición inicial + mitad de la profundidad
        # Z: base del piso + mitad de la altura
        obj.location = (x + width/2, y + depth/2, z_base + height/2)

        # Asignar material
        if obj.data.materials:
            obj.data.materials[0] = mat_wall
        else:
            obj.data.materials.append(mat_wall)

    # 4. Exportar a GLB (Formato ideal para web)
    bpy.ops.export_scene.gltf(filepath=output_path, export_format='GLB')

# Ejecutar lógica
try:
    with open(json_path, 'r') as f:
        data = json.load(f)
        # Si el JSON viene anidado en "house_model", lo extraemos
        if "house_model" in data:
            data = data["house_model"]
            
    create_house_from_json(data)
    print("✅ Modelo generado exitosamente en:", output_path)
except Exception as e:
    print(f"❌ Error en Blender Script: {e}")