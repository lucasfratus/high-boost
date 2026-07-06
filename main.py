import argparse
import os
import numpy as np
from skimage import io, img_as_float, img_as_ubyte
from pathlib import Path
from filtro import criar_filtro_media
from processamento import aplicar_high_boost
from visualizacao import normalizar_para_visualizacao


def ler_argumentos():
    parser = argparse.ArgumentParser(
        description="Aplica máscara de nitidez ou filtragem high-boost em uma imagem em tons de cinza."
    )

    parser.add_argument(
        "imagem",
        type=Path,
        help="Caminho da imagem de entrada."
    )

    parser.add_argument(
        "m",
        type=int,
        help="Dimensão da máscara de média. Deve ser um inteiro positivo e ímpar."
    )

    parser.add_argument(
        "k",
        type=float,
        help="Peso da filtragem high-boost. Use k=1 para máscara de nitidez e k>1 para high-boost."
    )

    parser.add_argument(
        "-o",
        "--saida",
        type=Path,
        default=Path("resultados"),
        help="Pasta onde as imagens resultantes serão salvas. Padrão: resultados."
    )

    args = parser.parse_args()

    args.saida.mkdir(parents=True, exist_ok=True)

    return args


def ler_img(caminho):
    """
    Carrega a imagem de um caminho e a converte para escala de cinza
    """
    arquivo_img = io.imread(caminho, as_gray = True)
    return img_as_float(arquivo_img)


def salvar_imagem(imagem, caminho):
    imagem = np.clip(imagem, 0, 1)
    imagem = img_as_ubyte(imagem)

    io.imsave(caminho, imagem)


def main():
    args = ler_argumentos()

    if (args.m <= 0) or (args.m % 2 == 0):
        raise("O argumento 'm' precisa ser um inteiro positivo e ímpar.")
    elif (args.k < 0):
        raise("O argumento 'k' precisa ser um número real maior ou igual a 0.")
    else:
        imagem = ler_img(args.imagem)
        m = args.m
        k = args.k

    filtro = criar_filtro_media(m)

    imagem_borrada, mascara, resultado = aplicar_high_boost(
        imagem,
        filtro,
        k
    )

    mascara_vis = normalizar_para_visualizacao(mascara)

    salvar_imagem(imagem_borrada, args.saida / "borrada.png")
    salvar_imagem(mascara_vis, args.saida / "mascara_normalizada.png")
    salvar_imagem(resultado, args.saida / "resultado.png")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()