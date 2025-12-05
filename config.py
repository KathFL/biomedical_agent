import os
from dotenv import load_dotenv

# Cargar el .env
load_dotenv()

# Variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SERP_API_KEY = os.getenv("SERP_API_KEY")