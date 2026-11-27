
from src.database.connection import conectar_banco
from src.ingestion.extract import extrair_dados
from src.transformation.transform import transformar_dados
from src.validation.validate import validar_dados
from src.loading.load import carregar_dados


def executar_pipeline():

    print("=" * 50)
    print("INICIANDO PIPELINE DE DADOS")
    print("=" * 50)

    try:

        # 1. Testar conexao
        engine = conectar_banco()

        with engine.connect() as conexao:
            resultado = conexao.exec_driver_sql(
                "SELECT version()"
            ).scalar()

            print("Conexao realizada com sucesso!")
            print(resultado)

        # 2. Extracao
        dados = extrair_dados()

        # 3. Transformacao
        dados_tratados = transformar_dados(dados)

        # 4. Validacao
        validar_dados(dados_tratados)

        # 5. Carga no PostgreSQL
        carregar_dados(dados_tratados)

        print("\n" + "=" * 50)
        print("PIPELINE EXECUTADA COM SUCESSO!")
        print("=" * 50)

    except Exception as erro:

        print("\nERRO NA EXECUCAO DA PIPELINE:")
        print(erro)

        raise


if __name__ == "__main__":
    executar_pipeline()
