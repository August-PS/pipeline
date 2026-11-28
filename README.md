# Pipeline de dados de e-commerce

Pipeline em Python e PostgreSQL que transforma nove arquivos CSV do dataset Olist
em tabelas para análise de vendas e entregas. O projeto preserva os dados de
origem, aplica regras de qualidade e cria uma estrutura para consultas de negócio.

## Fluxo dos dados

1. **Bronze** — preserva cópias dos CSVs originais em `data/bronze/`.
2. **Silver** — padroniza nomes e tipos de colunas, trata duplicidades e grava
   os dados em Parquet em `data/silver/`.
3. **Validação** — verifica tabelas vazias, chaves nulas ou duplicadas, valores
   financeiros negativos e notas de avaliação fora da faixa de 1 a 5.
4. **Staging** — carrega as tabelas tratadas no PostgreSQL.
5. **Analytics** — cria uma tabela fato com uma linha por item de pedido e
   dimensões de clientes, produtos e vendedores.

## Como executar

Você precisa de Python, PostgreSQL e dos nove arquivos CSV do dataset Olist.

1. Coloque os CSVs originais em `data/origem/`, mantendo os nomes dos arquivos.
2. Crie um banco PostgreSQL para o projeto.
3. Na raiz do projeto, crie um arquivo `.env` com as configurações do seu banco.
   Os valores abaixo são exemplos. Preencha com os dados da sua instalação.

   ```dotenv
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=nome_do_banco
   DB_USER=seu_usuario
   DB_PASSWORD=sua_senha
   ```

4. No terminal, com o ambiente virtual ativado, instale as dependências e
   execute o projeto.

   ```bash
   python -m pip install -r requirements.txt
   python main.py
   ```

5. Abra `sql/consultas.sql` no pgAdmin e execute as duas consultas no mesmo banco.

O pipeline recria as tabelas de staging e as tabelas analíticas do projeto a
cada execução. Use um banco dedicado para evitar substituir tabelas de outros
projetos. O arquivo `.env` é ignorado pelo Git.

## Indicadores

| Indicador | Definição |
| --- | --- |
| Valor dos produtos entregues | Soma do preço dos itens em pedidos entregues, sem frete. |
| Pedidos entregues | Contagem de pedidos distintos com itens na tabela fato e status de entregue. |
| Ticket médio sem frete | Valor dos produtos entregues dividido pela quantidade de pedidos entregues. |
| Entregas no prazo | Percentual de pedidos entregues até a data prometida, entre aqueles com as duas datas preenchidas. |