from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from src.config.settings import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)


def conectar_banco():

    url = URL.create(
        drivername="postgresql+psycopg2",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=int(DB_PORT),
        database=DB_NAME
    )

    engine = create_engine(url)

    return engine


def testar_conexao():

    engine = conectar_banco()

    with engine.connect() as conexao:

        resultado = conexao.execute(
            text("SELECT version();")
        )

        print("Conexão realizada com sucesso!")

        print(resultado.fetchone()[0])