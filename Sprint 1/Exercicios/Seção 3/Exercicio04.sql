SELECT
	autor.nome,
	autor.codautor,
	autor.nascimento,
	count(livro.autor) as quantidade
FROM autor
	LEFT JOIN livro
	ON autor.codautor = livro.autor
GROUP BY
	autor.codautor,
	autor.nome,
	autor.nascimento
ORDER BY REPLACE(REPLACE(REPLACE(autor.nome, 'Á', 'A'), 'É', 'E'), 'Í', 'I')
