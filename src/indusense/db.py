"""Connexion à la base PostgreSQL du projet, partagée par les notebooks InduSense.

Les accès sont lus dans les variables d'environnement (fichier .env chargé par le notebook avec python-dotenv).
"""
import os

from sqlalchemy import URL, create_engine, text


def get_engine(schema):
    """Moteur SQLAlchemy vers la base du .env ; crée le schéma demandé s'il n'existe pas."""
    url = URL.create("postgresql+psycopg", username=os.environ["DB_USER"], password=os.environ["DB_PASSWORD"],
                     host="localhost", port=int(os.environ["DB_PORT"]), database=os.environ["DB_NAME"])
    engine = create_engine(url)
    with engine.begin() as conn:
        conn.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{schema}"'))
    return engine
