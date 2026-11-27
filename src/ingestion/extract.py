
import pandas as pd
import shutil

from src.config.settings import DATA_ORIGEM, DATA_BRONZE


def extrair_dados():

    # Arquivos que serao utilizados na pipeline
    arquivos = {
        "clientes": "olist_customers_dataset.csv",
        "pedidos": "olist_orders_dataset.csv",
        "itens_pedido": "olist_order_items_dataset.csv",
        "produtos": "olist_products_dataset.csv",
        "vendedores": "olist_sellers_dataset.csv",
        "pagamentos": "olist_order_payments_dataset.csv",
        "avaliacoes": "olist_order_reviews_dataset.csv",
        "geolocalizacao": "olist_geolocation_dataset.csv",
        "traducao_categorias": "product_category_name_translation.csv"
    }

    dados = {}

    # Criar pasta Bronze
    DATA_BRONZE.mkdir(
        parents=True,
        exist_ok=True
    )

    # Verificar se todos os arquivos existem antes de iniciar
    arquivos_ausentes = []

    for arquivo in arquivos.values():

        caminho = DATA_ORIGEM / arquivo

        if not caminho.exists():
            arquivos_ausentes.append(arquivo)

    if arquivos_ausentes:
        raise FileNotFoundError(
            "Arquivos nao encontrados na pasta de origem:\n"
            + "\n".join(arquivos_ausentes)
        )

    # Extrair e copiar os arquivos
    for nome, arquivo in arquivos.items():

        caminho_origem = DATA_ORIGEM / arquivo
        caminho_bronze = DATA_BRONZE / arquivo

        # Copiar arquivo original para Bronze
        shutil.copy2(
            caminho_origem,
            caminho_bronze
        )

        # Ler os dados
        df = pd.read_csv(
            caminho_bronze,
            low_memory=False
        )

        dados[nome] = df

        print(
            f"{nome}: {len(df)} registros extraidos"
        )

    print("\nExtracao finalizada com sucesso!")

    return dados
