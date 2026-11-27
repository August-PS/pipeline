CREATE SCHEMA IF NOT EXISTS analytics;

-- Remover tabelas anteriores
DROP TABLE IF EXISTS analytics.fato_itens_pedido;
DROP TABLE IF EXISTS analytics.dim_clientes;
DROP TABLE IF EXISTS analytics.dim_produtos;
DROP TABLE IF EXISTS analytics.dim_vendedores;


-- DIMENSÃO CLIENTES
CREATE TABLE analytics.dim_clientes AS

SELECT DISTINCT
    id_cliente,
    id_unico_cliente,
    cidade,
    estado

FROM staging.clientes;


-- DIMENSÃO PRODUTOS
CREATE TABLE analytics.dim_produtos AS

SELECT DISTINCT
    id_produto,
    categoria_produto,
    peso_gramas

FROM staging.produtos;


-- DIMENSÃO VENDEDORES
CREATE TABLE analytics.dim_vendedores AS

SELECT DISTINCT
    id_vendedor,
    prefixo_cep,
    cidade,
    estado

FROM staging.vendedores;


-- TABELA FATO
CREATE TABLE analytics.fato_itens_pedido AS

SELECT

    i.id_pedido,
    i.numero_item,

    p.id_cliente,

    i.id_produto,
    i.id_vendedor,

    p.status_pedido,
    p.data_compra,

    i.preco,
    i.valor_frete,

    (i.preco + i.valor_frete) AS valor_total_item

FROM staging.itens_pedido i

INNER JOIN staging.pedidos p

    ON i.id_pedido = p.id_pedido;