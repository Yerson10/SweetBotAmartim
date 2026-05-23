#LIBRERIA PARA USAR GROQ PYTHON
from groq import Groq

# Cargar la clave de la API
client = Groq(api_key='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')

#REALIZAR UNA CONSULTA GROQ
completion = client.chat.completions.create(
    model='llama-3.3-70b-versatile',
    messages=[{"role": "user", "content": "¿Qué es Groq?"}]
)

print("SALIDA:", completion.choices[0].message.content)