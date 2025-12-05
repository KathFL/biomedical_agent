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