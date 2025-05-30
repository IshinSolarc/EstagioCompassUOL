SELECT
	editora.codeditora as CodEditora,
	editora.nome as NometEditora,
	count(*) as QuantidadeLivros
FROM livro
	LEFT JOIN editora
	on editora = editora.codeditora 
GROUP BY NometEditora
ORDER BY QuantidadeLivros DESC
LIMIT 5