SELECT
	vendedor.nmvdd as vendedor,
	SUM(vendas.qtd * vendas.vrunt) as valor_total_vendas,
	ROUND((SUM((vendas.qtd * vendas.vrunt) * vendedor.perccomissao))/100, 2) as comissao
FROM
	tbvendas as vendas
	LEFT JOIN tbvendedor as vendedor
	on vendas.cdvdd = vendedor.cdvdd
WHERE 
	vendas.status = "Concluído"
GROUP BY vendedor.cdvdd
ORDER BY comissao DESC 
