SELECT
	tbvendedor.cdvdd,
	tbvendedor.nmvdd 
FROM tbvendedor
	LEFT JOIN tbvendas
	on tbvendas.cdvdd = tbvendedor.cdvdd
GROUP BY tbvendedor.cdvdd
ORDER BY count(*) DESC
LIMIT 1