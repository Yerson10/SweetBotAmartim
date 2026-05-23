import os
import json
from datetime import datetime

# Nombre del archivo de la base de datos
DB_FILE = "tareas.json"
##DB_FILE = "products.json"
PRODUCTS_FILE = "products.json"
ORDERS_FILE = "orders.json"

def load_products():

    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
        return data["products"]

        # Cargar pedidos

def load_orders():

    with open(ORDERS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
        return data["orders"]

# Guardar pedidos

def save_orders(orders):

    with open(ORDERS_FILE, "w", encoding="utf-8") as f:
        json.dump({"orders": orders}, f, ensure_ascii=False, indent=4)

# Cargar las tareas del archivo o crear lista vacía
def load_tasks():
    # Cargar las tareas desde el archivo Json
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data["tasks"], data["next_id"]

        except:
            return [], 1
    else:
        return [], 1
    
# Cargar al iniciar
tasks_db, next_id = load_tasks()

def save_tasks():
    # Guardar la tarea en el archivo Json
    global next_id
    data = {
        "tasks": tasks_db,
        "next_id": next_id,
        "last_save": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def add_task(task):
    # Agregar una tarea a la base de datos
    tasks_db.append(task)
    save_tasks()

def update_task(task_id, updates):
    # Actualizar una tarea en la base de datos
    for task in tasks_db:
        if task["id"] == task_id:
            task.update(updates)
            save_tasks()
            return True
    return False

def get_all_tasks():
    # Retornar todas las tareas
    return tasks_db

def increment_next_id():
    # Incrementar el ID para la próxima tarea
    global next_id
    next_id +=1
    save_tasks()
    return next_id - 1