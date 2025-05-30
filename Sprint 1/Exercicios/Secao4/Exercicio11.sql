SELECT 
	cdcli,
	nmcli,
	SUM(qtd * vrunt) as gasto
FROM tbvendas
WHERE status = "Concluído"
GROUP BY cdcli
ORDER BY gasto DESC
LIMIT 1