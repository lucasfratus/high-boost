def normalizar_para_visualizacao(imagem):
    menor = imagem.min()
    maior = imagem.max()

    if maior == menor:
        return imagem * 0

    return (imagem - menor) / (maior - menor)