
def validar_dados(dados):

    chaves_primarias = {
        "clientes": ["id_cliente"],
        "pedidos": ["id_pedido"],
        "itens_pedido": ["id_pedido", "numero_item"],
        "produtos": ["id_produto"],
        "vendedores": ["id_vendedor"],
        "pagamentos": ["id_pedido", "sequencia_pagamento"],
        "avaliacoes": ["id_avaliacao", "id_pedido"],
        "geolocalizacao": None,
        "traducao_categorias": ["categoria_produto"]
    }

    for nome, df in dados.items():

        print(f"\nValidando: {nome}")

        if nome not in chaves_primarias:
            raise ValueError(f"Sem regra de validacao para {nome}")

        if df.empty:
            raise ValueError(f"A tabela {nome} esta vazia!")

        chaves = chaves_primarias[nome]

        if chaves is not None:

            colunas_ausentes = [
                coluna for coluna in chaves
                if coluna not in df.columns
            ]

            if colunas_ausentes:
                raise ValueError(
                    f"{nome}: colunas ausentes: {colunas_ausentes}"
                )

            duplicados = df.duplicated(subset=chaves).sum()

            if duplicados > 0:
                raise ValueError(
                    f"{nome}: {duplicados} chaves duplicadas!"
                )

            nulos = df[chaves].isnull().sum().sum()

            if nulos > 0:
                raise ValueError(
                    f"{nome}: {nulos} chaves nulas!"
                )

        print("Validacao concluida!")

    # Validar valores financeiros
    colunas_financeiras = {
        "itens_pedido": ["preco", "valor_frete"],
        "pagamentos": ["valor_pagamento"]
    }

    for tabela, colunas in colunas_financeiras.items():

        for coluna in colunas:

            if (dados[tabela][coluna] < 0).any():
                raise ValueError(
                    f"{tabela}: valores negativos em {coluna}!"
                )

    # Validar notas
    notas = dados["avaliacoes"]["nota_avaliacao"]

    if not notas.dropna().between(1, 5).all():
        raise ValueError("Notas de avaliacao fora do intervalo de 1 a 5!")

    print("\nTodos os testes foram aprovados!")

    return True
