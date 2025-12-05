import requests
import os

def search_google(query: str):
    api_key = os.getenv("SERP_API_KEY")
    url = "https://serpapi.com/search"

    params = {
        "engine": "google",
        "q": query,
        "api_key": api_key
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "error" in data:
        return f"Error en SerpAPI: {data['error']}"

    # Extraer los primeros resultados
    results = data.get("organic_results", [])
    if not results:
        return "No se encontraron resultados."

    texts = [r.get("snippet", "") for r in results if r.get("snippet")]

    return "\n".join(texts[:3])  # devolver 3 resultados limpios


"""
import requests
from config import SERP_API_KEY

def serp_search(query: str) -> str:
    Realiza una búsqueda usando SerpAPI y devuelve los primeros resultados.

    url = "https://serpapi.com/search.json"

    params = {
        "q": query,
        "engine": "google",
        "api_key": SERP_API_KEY
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return f"Error en la búsqueda: {response.text}"

    data = response.json()

    # Extraer resultados orgánicos si existen
    organic = data.get("organic_results", [])

    if not organic:
        return "No se encontraron resultados en SerpAPI."

    # Tomar solo los primeros tres resultados
    formatted = "\n".join(
        f"- {item.get('title', 'Sin título')} → {item.get('link', '')}"
        for item in organic[:3]
    )

    return f"Resultados principales:\n{formatted}"

"""