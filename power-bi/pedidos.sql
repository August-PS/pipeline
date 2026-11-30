SELECT
    id_pedido,
    id_cliente,
    data_compra::date AS data_compra,
    data_entrega_cliente::date AS data_entrega,
    data_entrega_estimada::date AS data_prometida,
    CASE
        WHEN status_pedido IS DISTINCT FROM 'delivered' THEN 'Não entregue'
        WHEN data_entrega_cliente IS NULL OR data_entrega_estimada IS NULL THEN 'Sem datas'
        WHEN data_entrega_cliente::date <= data_entrega_estimada::date THEN 'No prazo'
        ELSE 'Em atraso'
    END AS situacao_prazo
FROM staging.pedidos;
