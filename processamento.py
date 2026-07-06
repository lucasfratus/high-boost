def criar_matriz_zerada(altura, largura):
    """
    Cria um matriz de dimensões altura x largura preenchida com "0.0"
    """
    matriz = []

    for i in range(altura):
        linha = []

        for j in range(largura):
            linha.append(0.0)

        matriz.append(linha)

    return matriz



def refletir_indice(indice, tamanho):
    """
    Ajusta um índice fora dos limites de uma dimensão da imagem usando o tratamentode borda por reflexão.
    tamanho precisa ser maior que 0.

    Quando a máscara do filtro acessa uma posição fora da imagem, o índice é refletido para dentro
    do intervalo válido, evitando o uso de zero padding ou recorte de vizinhança

    Retorna um índice válido no intervalo [0, tamanho - 1].

    Exemplo:
    Imagem com tamanho = 5:
        índices válidos: 0, 1, 2, 3, 4
        índices fora da imagem são refletidos:
            -1 = 0
            -2 = 1
            5 = 4
            6 = 3
    """
    if tamanho <= 0:
        raise ValueError("O tamanho da dimensão deve ser maior que zero.")
    
    while indice < 0 or indice >= tamanho:
        if indice < 0:
            indice = -indice - 1
        elif indice >= tamanho:
            indice = 2 * tamanho - indice - 1

    return indice


def aplicar_filtro(imagem, filtro):
    """
    Aplica manualmente um filtro espacial linear sobre uma imagem em tons de cinza.

    Para cada pixel da imagem, a função percorre a vizinhança definida pela
    máscara do filtro e calcula a soma ponderada entre os pixels vizinhos e os
    coeficientes da máscara. A borda da imagem é tratada por reflexão.

    
    """
    altura = len(imagem)
    largura = len(imagem[0])

    m = len(filtro)
    raio = m // 2

    imagem_filtrada = criar_matriz_zerada(altura, largura)

    for y in range(altura):
        for x in range(largura):
            soma = 0.0

            for i in range(m):
                for j in range(m):
                    desloc_y = i - raio
                    desloc_x = j - raio

                    vizinho_y = refletir_indice(y + desloc_y, altura)
                    vizinho_x = refletir_indice(x + desloc_x, largura)

                    soma += imagem[vizinho_y][vizinho_x] * filtro[i][j]

            imagem_filtrada[y][x] = soma

    return imagem_filtrada


def aplicar_high_boost(imagem, filtro, k):
    imagem_borrada = aplicar_filtro(imagem, filtro)

    mascara = imagem - imagem_borrada

    resultado = imagem + k * mascara

    return imagem_borrada, mascara, resultado