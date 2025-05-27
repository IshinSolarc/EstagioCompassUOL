SELECT 
	DISTINCT autor.codautor,
	autor.nome,
	count(*) as quantidade_publicacoes
FROM livro
	INNER JOIN autor
	on livro.autor = autor.codautor
GROUP BY autor.codautor
ORDER BY quantidade_publicacoes DESC
LIMIT 1;