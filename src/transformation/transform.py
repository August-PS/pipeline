
import pandas as pd

from src.config.settings import DATA_SILVER


def transformar_dados(dados):

    DATA_SILVER.mkdir(
        parents=True,
        exist_ok=True
    )

    # Padronização dos nomes das colunas
    mapeamento = {

        "clientes": {
            "customer_id": "id_cliente",
            "customer_unique_id": "id_unico_cliente",
            "customer_zip_code_prefix": "prefixo_cep",
            "customer_city": "cidade",
            "customer_state": "estado"
        },

        "pedidos": {
            "order_id": "id_pedido",
            "customer_id": "id_cliente",
            "order_status": "status_pedido",
            "order_purchase_timestamp": "data_compra",
            "order_approved_at": "data_aprovacao",
            "order_delivered_carrier_date": "data_entrega_transportadora",
            "order_delivered_customer_date": "data_entrega_cliente",
            "order_estimated_delivery_date": "data_entrega_estimada"
        },

        "itens_pedido": {
            "order_id": "id_pedido",
            "order_item_id": "numero_item",
            "product_id": "id_produto",
            "seller_id": "id_vendedor",
            "shipping_limit_date": "data_limite_envio",
            "price": "preco",
            "freight_value": "valor_frete"
        },

        "produtos": {
            "product_id": "id_produto",
            "product_category_name": "categoria_produto",
            "product_name_lenght": "tamanho_nome",
            "product_description_lenght": "tamanho_descricao",
            "product_photos_qty": "quantidade_fotos",
            "product_weight_g": "peso_gramas",
            "product_length_cm": "comprimento_cm",
            "product_height_cm": "altura_cm",
            "product_width_cm": "largura_cm"
        },

        "vendedores": {
            "seller_id": "id_vendedor",
            "seller_zip_code_prefix": "prefixo_cep",
            "seller_city": "cidade",
            "seller_state": "estado"
        },

        "pagamentos": {
            "order_id": "id_pedido",
            "payment_sequential": "sequencia_pagamento",
            "payment_type": "tipo_pagamento",
            "payment_installments": "parcelas",
            "payment_value": "valor_pagamento"
        },

        "avaliacoes": {
            "review_id": "id_avaliacao",
            "order_id": "id_pedido",
            "review_score": "nota_avaliacao",
            "review_comment_title": "titulo_comentario",
            "review_comment_message": "mensagem_comentario",
            "review_creation_date": "data_criacao_avaliacao",
            "review_answer_timestamp": "data_resposta_avaliacao"
        },

        "geolocalizacao": {
            "geolocation_zip_code_prefix": "prefixo_cep",
            "geolocation_lat": "latitude",
            "geolocation_lng": "longitude",
            "geolocation_city": "cidade",
            "geolocation_state": "estado"
        },

        "traducao_categorias": {
            "product_category_name": "categoria_produto",
            "product_category_name_english": "categoria_produto_ingles"
        }
    }

    # Colunas que devem ser convertidas para data
    colunas_datas = {
        "pedidos": [
            "data_compra",
            "data_aprovacao",
            "data_entrega_transportadora",
            "data_entrega_cliente",
            "data_entrega_estimada"
        ],

        "itens_pedido": [
            "data_limite_envio"
        ],

        "avaliacoes": [
            "data_criacao_avaliacao",
            "data_resposta_avaliacao"
        ]
    }

    # Colunas que devem ser convertidas para números
    colunas_numericas = {
        "itens_pedido": [
            "preco",
            "valor_frete"
        ],

        "pagamentos": [
            "sequencia_pagamento",
            "parcelas",
            "valor_pagamento"
        ],

        "produtos": [
            "tamanho_nome",
            "tamanho_descricao",
            "quantidade_fotos",
            "peso_gramas",
            "comprimento_cm",
            "altura_cm",
            "largura_cm"
        ],

        "avaliacoes": [
            "nota_avaliacao"
        ],

        "geolocalizacao": [
            "latitude",
            "longitude"
        ]
    }

    dados_tratados = {}

    for nome, df in dados.items():

        df = df.copy()

        # Verificar se existe mapeamento para o dataset
        if nome not in mapeamento:
            raise ValueError(
                f"Não existe mapeamento para o dataset: {nome}"
            )

        # Renomear colunas
        df.rename(
            columns=mapeamento[nome],
            inplace=True
        )

        # Remover duplicidades exatas
        # Geolocalização é mantida sem essa remoção
        if nome != "geolocalizacao":
            df.drop_duplicates(inplace=True)

        # Converter datas
        for coluna in colunas_datas.get(nome, []):

            df[coluna] = pd.to_datetime(
                df[coluna],
                errors="coerce"
            )

        # Converter valores numéricos
        for coluna in colunas_numericas.get(nome, []):

            df[coluna] = pd.to_numeric(
                df[coluna],
                errors="coerce"
            )

        # Salvar na camada Silver
        caminho = DATA_SILVER / f"{nome}.parquet"

        df.to_parquet(
            caminho,
            index=False
        )

        dados_tratados[nome] = df

        print(
            f"{nome}: transformação concluída "
            f"({len(df)} registros)"
        )

    print("\nTransformação finalizada com sucesso!")

    return dados_tratados
