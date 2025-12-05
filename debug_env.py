import os
from dotenv import load_dotenv

print("Directorio actual:", os.getcwd())
print("¿Existe .env aquí?:", os.path.exists(".env"))
print("Listando archivos del directorio actual:")
print(os.listdir("."))

load_dotenv()

print("OPENAI:", os.getenv("OPENAI_API_KEY"))
print("SERP:", os.getenv("SERP_API_KEY"))