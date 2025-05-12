import os
from dotenv import load_dotenv

# Cargar las variables definidas en el archivo .env (si existe)
load_dotenv()


class Config:
    MONGO_URI = os.getenv("MONGO_URI")
    POSTGRES_URI = os.getenv("POSTGRES_URI")
    SECRET_KEY = os.getenv("SECRET_KEY",)
    ALGORITHM = "HS256"


config = Config()
