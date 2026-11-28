from src.config.settings import ROOT_DIR
from src.database.connection import conectar_banco
from src.ingestion.extract import extrair_dados
from src.loading.load import carregar_dados
from src.transformation.transform import transformar_dados
from src.validation.validate import validar_dados


def executar_pipeline():
    print("=" * 50)
    print("INICIANDO PIPELINE DE DADOS")
    print("=" * 50)

    try:
        # 1. Testar a conexão com o PostgreSQL
        engine = conectar_banco()

        with engine.connect() as conexao:
            versao = conexao.exec_driver_sql("SELECT version()").scalar()
            print("Conexão realizada com sucesso!")
            print(versao)

        # 2. Extrair os dados de origem
        dados = extrair_dados()

        # 3. Padronizar os dados e gerar os arquivos Parquet
        dados_tratados = transformar_dados(dados)

        # 4. Validar os dados antes da carga
        validar_dados(dados_tratados)

        # 5. Carregar os dados no esquema staging
        carregar_dados(dados_tratados)

        # 6. Construir as tabelas analíticas no PostgreSQL
        arquivo_modelagem = ROOT_DIR / "sql" / "02_modelagem_analitica.sql"
        sql_modelagem = arquivo_modelagem.read_text(encoding="utf-8-sig")

        with engine.begin() as conexao:
            conexao.exec_driver_sql(sql_modelagem)

        print("Modelagem analítica concluída!")
        print("\n" + "=" * 50)
        print("PIPELINE EXECUTADO COM SUCESSO!")
        print("=" * 50)

    except Exception as erro:
        print("\nERRO NA EXECUÇÃO DO PIPELINE:")
        print(erro)
        raise


if __name__ == "__main__":
    executar_pipeline()
