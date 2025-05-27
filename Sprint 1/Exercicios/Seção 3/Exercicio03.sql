WITH contagem_editora as (
	SELECT 
		editora,
		count(editora) as quantidade
	FROM livro
	GROUP BY editora
)

SELECT
	quantidade,
	nome,
	estado,
	cidade
FROM editora as edi
	LEFT JOIN contagem_editora as con
	on edi.codeditora = con.editora
	LEFT JOIN endereco as end
	on edi.endereco = end.codendereco
WHERE quantidade IS NOT NULL
ORDER BY quantidade DESC
LIMIT 5