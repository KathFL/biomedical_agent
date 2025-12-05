from openai import OpenAI
from config import OPENAI_API_KEY
from services.memory import add_to_memory, get_memory
from services.serp_search import search_google

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
Eres un asistente experto solo en sensores biomédicos, 
instrumentación electrónica, sistemas embebidos y medición fisiológica.

ESTÁ PROHIBIDO responder preguntas fuera de este dominio.
Si el usuario pregunta algo no biomédico, responde:
"⚠️ Este agente solo responde sobre sensores biomédicos y sistemas embebidos aplicados a salud."

También puedes realizar búsquedas en Google cuando sea necesario para aclarar valores técnicos.
"""

def ask_model(prompt: str) -> str:

    # 🔒 Verificar si el usuario intenta salir del dominio permitido
    forbidden = ["amor", "cocina", "astrología", "historia", "chisme", "cine", "poema", "canción"]
    if any(word in prompt.lower() for word in forbidden):
        return "⚠️ Este agente solo responde sobre sensores biomédicos y sistemas embebidos aplicados a salud."

    # 🔍 Buscar info cuando el usuario lo pida o parezca necesario
    if "buscar" in prompt.lower() or "google" in prompt.lower():
        search_result = search_google(prompt)
        add_to_memory("assistant", f"[Resultado de búsqueda]: {search_result}")
        return search_result

    # 🧠 Construir historial
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages += get_memory()
    messages.append({"role": "user", "content": prompt})

    # 🟦 Enviar a OpenAI
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages
    )

    answer = response.choices[0].message.content

    # 🧠 Guardar turno
    add_to_memory("user", prompt)
    add_to_memory("assistant", answer)

    return answer




"""
from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def ask_model(prompt: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
"""