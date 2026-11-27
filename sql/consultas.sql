SELECT
    ROUND(SUM(preco)::numeric, 2) AS faturamento

FROM analytics.fato_itens_pedidos;