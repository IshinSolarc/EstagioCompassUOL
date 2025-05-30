SELECT 
    cdpro,
    nmcanalvendas,
    nmpro,
    SUM(qtd) AS quantidade_vendas
FROM tbvendas
WHERE 
    status = 'Concluído'
    AND nmcanalvendas IN ('Matriz', 'Ecommerce')
GROUP BY cdpro, nmcanalvendas, nmpro
ORDER BY quantidade_vendas ASC
LIMIT 10;