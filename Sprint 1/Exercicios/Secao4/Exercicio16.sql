WITH vendas_concluidas as (
	SELECT *
	FROM tbvendas
	WHERE status = 'Concluído'
)

SELECT 
	estado,
	nmpro,
	ROUND(AVG(qtd),4) as quantidade_media
FROM vendas_concluidas
GROUP BY estado, nmpro
ORDER BY estado, nmpro