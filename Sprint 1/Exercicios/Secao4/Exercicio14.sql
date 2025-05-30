SELECT 
	estado,
	ROUND(AVG(qtd * vrunt), 2) as gastomedio
FROM tbvendas
WHERE status = 'Concluído'
GROUP BY estado 
ORDER BY gastomedio DESC