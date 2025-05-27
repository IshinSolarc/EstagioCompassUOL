SELECT
	tbestoqueproduto.cdpro,
	nmpro
FROM
	tbestoqueproduto
	LEFT JOIN tbvendas
	on tbvendas.cdpro = tbestoqueproduto.cdpro
WHERE dtven BETWEEN '2014-02-03' and '2018-02-02'
GROUP BY tbestoqueproduto.cdpro
ORDER BY count(*) DESC
LIMIT 1