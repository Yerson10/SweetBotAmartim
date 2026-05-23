import json
from datetime import datetime
#from database import add_task, update_task, get_all_tasks, increment_next_id, load_products
from database import load_products, load_orders, save_orders

products = load_products()

# Mostrar catálogo
def show_catalog():

    return {
        "productos": products
    }

# Recomendar producto
def recommend_product(event_type):

    recommendations = [
        p for p in products
        if event_type.lower() in p["category"].lower()
    ]

    return {
        "evento": event_type,
        "recomendaciones": recommendations
    }

    # Cotizar producto
def quote_order(product_name):

    for product in products:

        if product_name.lower() in product["name"].lower():

            return {
                "producto": product["name"],
                "precio": product["price"],
                "descripcion": product["description"]
            }

    return {
        "error": "Producto no encontrado"
    }

# Crear pedido

def create_order(customer, product, quantity):

    orders = load_orders()

    new_order = {
        "id": len(orders) + 1,
        "customer": customer,
        "product": product,
        "quantity": quantity,
        "status": "pendiente",
        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    orders.append(new_order)

    save_orders(orders)

    return {
        "mensaje": "Pedido creado correctamente",
        "pedido": new_order
    }

# Listar pedidos

def list_orders():

    return {
        "pedidos": load_orders()
    }

# Completar pedido

def complete_order(order_id):

    orders = load_orders()

    for order in orders:

        if order["id"] == order_id:

            order["status"] = "completado"

            save_orders(orders)

            return {
                "mensaje": "Pedido completado",
                "pedido": order
            }

    return {
        "error": "Pedido no encontrado"
    }

# FAQ

def answer_faq(question):

    faq = {
        "horarios": "Atendemos de lunes a sábado de 8am a 7pm",
        "entregas": "Realizamos entregas en Neiva y alrededores",
        "sabores": "Tenemos chocolate, vainilla y red velvet"
    }

    for key, value in faq.items():

        if key in question.lower():

            return {
                "respuesta": value
            }

    return {
        "respuesta": "Por favor comunícate con Amartim para más información"
    }

#####
# Función 1: Crear una nueva tarea
def create_task(title, description, priority):
    task_id = increment_next_id()
    
    new_task = {
        "id": task_id,
        "title": title,
        "description": description if description else "(sin descripción)",
        "priority": priority,
        "completed": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    add_task(new_task)

    return {
        "status": "Tarea creada con éxito",
        "task_id": new_task["id"],
        "title": title,
        "priority": priority
    }

#####
# Función 2: Listar tareas
def list_tasks(filter_type="todas"):
    tasks_db = get_all_tasks()

    # Filtros
    if filter_type == "todas":
        result = tasks_db
    elif filter_type == "alta":
        result = [task for task in tasks_db if task["priority"] == "alta"]
    elif filter_type == "media":
        result = [task for task in tasks_db if task["priority"] == "media"]
    elif filter_type == "baja":
        result = [task for task in tasks_db if task["priority"] == "baja"]
    elif filter_type == "completadas":
        result = [task for task in tasks_db if task["completed"]]
    elif filter_type == "pendientes":
        result = [task for task in tasks_db if not task["completed"]]
    else:
        result = []
    
    # Formatear la salida
    formatted_tasks = []
    for task in result:
        status = "HECHA" if task["completed"] else "PENDIENTE"
        formatted_tasks.append({
            "id": task["id"],
            "title": task["title"],
            "priority": task["priority"],
            "estado": status,
            "descripción": task["description"]
        })

    return{
        "filtro": filter_type,
        "cantidad": len(formatted_tasks),
        "tareas": formatted_tasks
    }

#####
# Función 3: Tareas completadas
def complete_task(task_id):
    tasks_db = get_all_tasks()

    # Buscar la tarea por ID
    task = next((task for task in tasks_db if task["id"] == task_id), None)

    if task:
        update_task(task_id, {"completed": True})
        return {
            "status": "Tarea marcada como completada",
            "title": task["title"],
            "completada": True
        }
    else:
       return{
           "error:" f"No se encontró tarea con ID {task_id}"
       }

#####
# Función 4: Obtener estadísticas
def get_statistics():
    tasks_db = get_all_tasks()

    total = len(tasks_db)
    completadas = sum(1 for task in tasks_db if task["completed"])
    pendientes = total - completadas

    by_priority ={
        "alta": sum(1 for task in tasks_db if task["priority"] == "alta"),
        "media": sum(1 for task in tasks_db if task["priority"] == "media"),
        "baja": sum(1 for task in tasks_db if task["priority"] == "baja")
    }

    return{
        "total_tareas": total,
        "completadas": completadas,
        "pendientes": pendientes,
        "por_prioridad": by_priority,
        "porcentaje_completadas": f"{(completadas/total*100):.2f}%" if total > 0 else "N/A" 
    }