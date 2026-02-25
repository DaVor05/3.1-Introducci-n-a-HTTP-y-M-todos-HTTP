from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Simulación de base de datos (Lista en memoria)
inventario = [
    {"id": 1, "nombre": "Zanahoria", "cantidad": 50},
    {"id": 2, "nombre": "Pepino", "cantidad": 30}
]

@csrf_exempt # Necesario para probar POST/PUT/DELETE sin tokens de seguridad
def inventario_verduras(request):
    global inventario  # Declaración global al inicio para evitar errores de sintaxis

    # --- MÉTODO GET: Consultar datos ---
    if request.method == "GET":
        return JsonResponse(inventario, safe=False, status=200)

    # --- MÉTODO POST: Crear datos ---
    elif request.method == "POST":
        data = json.loads(request.body)
        inventario.append(data)
        return JsonResponse({"mensaje": "Verdura agregada", "datos": data}, status=201)

    # --- MÉTODO PUT: Actualizar datos (Simulado) ---
    elif request.method == "PUT":
        data = json.loads(request.body)
        id_buscar = data.get("id")
        
        for verdura in inventario:
            if verdura["id"] == id_buscar:
                verdura.update(data)
                return JsonResponse({"mensaje": "Actualizado correctamente"}, status=200)
        
        return JsonResponse({"error": "No encontrado"}, status=404)

    # --- MÉTODO DELETE: Eliminar datos (Simulado) ---
    elif request.method == "DELETE":
        data = json.loads(request.body)
        id_eliminar = data.get("id")
        
        inventario = [v for v in inventario if v["id"] != id_eliminar]
        return JsonResponse({"mensaje": f"ID {id_eliminar} eliminado"}, status=200)

    return HttpResponse("Método no permitido", status=405)