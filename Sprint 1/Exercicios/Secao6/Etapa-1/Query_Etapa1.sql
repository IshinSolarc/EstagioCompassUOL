SELECT 
	livro.cod as CodLivro,
	livro.titulo as Titulo,
	livro.autor as CodAutor,
	autor.nome as NomeAutor,
	livro.valor as Valor,
	editora.codeditora as CodEditora,
	editora.nome as NomeEditora
FROM LIVRO
	LEFT JOIN autor
	on codautor = autor
	LEFT JOIN editora
	on codeditora = editora
ORDER BY valor DESC
LIMIT 10