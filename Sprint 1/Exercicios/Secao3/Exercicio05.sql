WITH editoras_fora_do_sul AS (
    SELECT *
    FROM editora
    LEFT JOIN endereco ON editora.endereco = endereco.codendereco
    WHERE endereco.estado NOT IN ('PARANÁ', 'RIO GRANDE DO SUL', 'SANTA CATARINA')
),
livros_de_editoras_fora_do_sul AS (
    SELECT livro.*
    FROM livro
    INNER JOIN editoras_fora_do_sul AS edi ON livro.editora = edi.codeditora
)

SELECT DISTINCT autor.nome
FROM autor
INNER JOIN livros_de_editoras_fora_do_sul AS liv ON autor.codautor = liv.autor
ORDER BY autor.nome ASC;