-- Valor dos produtos em pedidos entregues e ticket médio, ambos sem frete.
SELECT
    ROUND(SUM(preco)::numeric, 2) AS valor_produtos_entregues_sem_frete,
    COUNT(DISTINCT id_pedido) AS pedidos_entregues,
    ROUND(
        SUM(preco)::numeric / NULLIF(COUNT(DISTINCT id_pedido), 0),
        2
    ) AS ticket_medio_sem_frete
FROM analytics.fato_itens_pedido
WHERE status_pedido = 'delivered';

-- Percentual de entregas no prazo entre pedidos com as duas datas preenchidas.
SELECT
    COUNT(*) AS pedidos_avaliados,
    COUNT(*) FILTER (
        WHERE data_entrega_cliente::date <= data_entrega_estimada::date
    ) AS pedidos_no_prazo,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE data_entrega_cliente::date <= data_entrega_estimada::date
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS percentual_entregas_no_prazo
FROM staging.pedidos
WHERE status_pedido = 'delivered'
  AND data_entrega_cliente IS NOT NULL
  AND data_entrega_estimada IS NOT NULL;