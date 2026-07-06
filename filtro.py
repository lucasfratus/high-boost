def criar_filtro_media(m):
    """
    Monta o filtro da média simples m x m
    """
    if m <= 0:
        raise ValueError("O valor de m deve ser positivo.")

    if m % 2 == 0:
        raise ValueError("O valor de m deve ser ímpar.")
    
    valor = 1 / (m * m)

    filtro = []

    for i in range(m):
        linha = []

        for j in range(m):
            linha.append(valor)

        filtro.append(linha)
    return filtro