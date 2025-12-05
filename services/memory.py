conversation_history = []
MAX_TURNS = 10  # número de turnos que recuerda

def add_to_memory(role, content):
    global conversation_history
    conversation_history.append({"role": role, "content": content})

    if len(conversation_history) > MAX_TURNS:
        conversation_history = conversation_history[-MAX_TURNS:]

def get_memory():
    return conversation_history