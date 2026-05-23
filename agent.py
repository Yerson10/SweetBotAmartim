#LIBRERIAS PARA ABRIR ARCHIVOS Y MANEJAR RUTAS
import os
#LIBRERIA JSON PARA MANEJAR DATOS EN FORMATO JSON
import json
# Libreria para usar Groq en Python
from groq import Groq
# Libreria para cargar variables de entorno desde un archivo .env
from dotenv import load_dotenv
# Libreria para las herramientas
from tools import tools
# Libreria para las funciones del agente
#from functions import create_task, list_tasks, complete_task, get_statistics
from functions import (
    show_catalog,
    recommend_product,
    quote_order,
    create_order,
    list_orders,
    complete_order,
    answer_faq
)

# Cargar variable del entorno desde el archivo .env
load_dotenv()

# Iniciar el cliente para Groq con la clave de la API
client = Groq(api_key=os.getenv('GROQ_API_KEY'))

#####################
# Función auxiliar: Ejecutar una herramienta

# Ejecutar herramientas
def execute_tool(tool_name, tool_input):

    if tool_name == "show_catalog":
        return show_catalog()

    elif tool_name == "recommend_product":
        return recommend_product(tool_input["event_type"])

    elif tool_name == "quote_order":
        return quote_order(tool_input["product_name"])

    elif tool_name == "create_order":
        return create_order(
            tool_input["customer"],
            tool_input["product"],
            tool_input["quantity"]
        )

    elif tool_name == "list_orders":
        return list_orders()

    elif tool_name == "complete_order":
        return complete_order(int(tool_input["order_id"]))

    elif tool_name == "answer_faq":
        return answer_faq(tool_input["question"])

# Ejecutar agente
def run_sweetbot(user_message):

    messages = [
        {
            "role": "system",
            "content": """
            Eres SweetBot Amartim.

            Eres un agente inteligente de tareas especializado en:
            - atención al cliente
            - pedidos
            - recomendaciones
            - cotizaciones
            - gestión de pedidos
            - repostería

            Debes usar herramientas automáticamente.
            """
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        tools=tools,
        tool_choice="auto",
        temperature=0.7
    )

    response_message = response.choices[0].message

    if response_message.tool_calls:

        tool_call = response_message.tool_calls[0]

        function_name = tool_call.function.name

        function_args = json.loads(tool_call.function.arguments)

        tool_result = execute_tool(
            function_name,
            function_args
        )

        messages.append({
            "role": "assistant",
            "content": response_message.content or "Ejecutando herramienta"
        })

        messages.append({
            "tool_call_id": tool_call.id,
            "role": "tool",
            "name": function_name,
            "content": json.dumps(tool_result, ensure_ascii=False)
        })

        second_response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )

        return second_response.choices[0].message.content

    return response_message.content

######################
# Función principal del agente: Ejecutar el agente
def run_task_agent(user_message):
    try:
        print("--------------------------")
        print("EL AGENTE HA INICIADO (Groq 100% gratuito)")
        print("--------------------------")
        print(f"USUARIO: {user_message}\n")

        # Historial de los mensajes
        messages =[
            {"role": "system", "content": "Eres un asistente de tareas específicas. Usa las tareas y herramientas disponibles para resolver el problema del usuario."},
            {"role": "user", "content": user_message}
        ]

        # Loop principal del agente
        continue_loop = True
        iteration = 0

        while continue_loop:
            iteration +=1
            print(f"ITERACION {iteration}")
            print("GROQ: Estoy pensando...")

            # Llamar a Groq para obtener la respuesta del agente
            response = client.chat.completions.create(
                model='llama-3.3-70b-versatile',
                messages=messages,
                tools=tools,
                tool_choice="auto",
                temperature=0.7,
                max_tokens=2000
            )

            # Respuesta del agente
            response_message = response.choices[0].message
            messages.append(response_message)

            # Procesar la respuesta del agente
            if response_message.content:
                print(f"GROQ: {response_message.content}")

            # Procesar herramientas
            tool_calls = response_message.tool_calls

            if tool_calls:
                for tool_call in tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)

                    print(f"GROQ va a usar: {function_name}")
                    print(f" Parametros: {json.dumps(function_args, ensure_ascii=False)}")

                    # Ejecutar la herramienta y obtener el resultado
                    tool_result = execute_tool(function_name, function_args)
                    print(f"Resultado: {json.dumps(tool_result, ensure_ascii=False)}")

                    # Agragar el resultado al historial
                    messages.append({
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": function_name,
                        "content": json.dumps(tool_result, ensure_ascii=False)
                    })
            else:
                continue_loop = False


            # Terminar si el modelo lo decide
            if response.choices[0].finish_reason == "stop":
                continue_loop = False
        
        print("----------------------------")
        print("EL AGENTE HA TERMINADO")
        print("----------------------------")


    except Exception as e:
        error_str = str(e)
        print(f"Error: {error_str}")

###########
# Funcion para múltiples tareas
def run_multiple_tasks(queries):
    for query in queries:
        run_task_agent(query)
        print("\n")


###########
# Ejecutar el agente con un mensaje de ejemplo
if __name__ == "__main__":
    run_multiple_tasks([
        "Crea una tarea de prioridad alta: preparar la clase de matemáticas para el lunes",
        "¿cuántas tareas tengo pendientes? Muestra todas las de alta prioridad",
        "Marca la tarea que creo como completada y genera un resumen del progreso"
    ])