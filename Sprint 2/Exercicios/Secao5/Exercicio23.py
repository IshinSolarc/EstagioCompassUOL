def calcular_valor_maximo(operadores,operandos) -> float:
    conjunto = zip(operadores, operandos)
    
    valores = list(
        map(
            lambda op:
            op[1][0] + op[1][1] if op[0] == '+' else
            op[1][0] - op[1][1] if op[0] == '-' else
            op[1][0] / op[1][1] if op[0] == '/' else
            op[1][0] / op[1][1] if op[0] == '*' else
            op[1][0] % op[1][1] if op[0] == '%' else
            None,
            conjunto
        )
    )
    
    return max(valores)
