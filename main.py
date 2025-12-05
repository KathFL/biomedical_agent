from services.openai_client import ask_model

def main():
    print("Agente biomédico iniciado. Escribe 'salir' para terminar.\n")

    while True:
        user_input = input("Escribe tu pregunta: ")

        if user_input.lower() in ["salir", "exit", "quit"]:
            print("\n👋 Saliendo del agente...")
            break

        answer = ask_model(user_input)

        print("\n🤖 Respuesta del modelo:\n")
        print(answer)
        print("\n-----------------------------\n")

if __name__ == "__main__":
    main()


"""
from services.openai_client import ask_model
from services.serp_search import serp_search

def main():
    user_input = input("Escribe tu pregunta: ")

    # Si el usuario pide que busque algo (ej: "buscar diabetes causas")
    if "buscar" in user_input.lower():
        query = user_input.lower().replace("buscar", "").strip()
        search_results = serp_search(query)
        print("\n📌 Resultados de búsqueda:\n")
        print(search_results)
    else:
        # Si es una pregunta normal → Claude
        answer = ask_model(user_input)
        print("\n🤖 Respuesta del modelo:\n")
        print(answer)

if __name__ == "__main__":
    main()
"""