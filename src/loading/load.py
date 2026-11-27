from src.database.connection import conectar_banco

from sqlalchemy import text


def carregar_dados(dados):

    engine = conectar_banco()

    # Criar esquema intermediário
    with engine.begin() as conexao:

        conexao.execute(
            text("CREATE SCHEMA IF NOT EXISTS staging;")
        )

    # Carregar cada DataFrame
    for nome, df in dados.items():

        df.to_sql(
            name=nome,
            con=engine,
            schema="staging",
            if_exists="replace",
            index=False,
            chunksize=1000,
            method="multi"
        )

        print(
            f"Tabela staging.{nome} carregada com sucesso!"
        )

    print("\nCarregamento finalizado!")