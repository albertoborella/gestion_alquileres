import reflex as rx
import os
from dotenv import load_dotenv
import app.models

# Esto asegura que busque el .env en la misma carpeta donde está este script
basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, ".env"))

db_url = os.getenv("DATABASE_URL", "sqlite:///alquileres.db")

print(f"🚀 Conectado a la base de datos: {db_url}")

config = rx.Config(
    app_name="app",
    db_url=db_url,
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)
