import re

from PyPDF2 import PdfReader


NUMEROS_POR_PALPITE_PADRAO = 15
MINIMO_DEZENAS_POR_PALPITE = 10
MAXIMO_DEZENAS_POR_PALPITE = 40


def _extrair_inteiros(texto):
    """Extrai dezenas mesmo quando o PDF usa espacos ou pontuacao irregular."""
    return [int(numero) for numero in re.findall(r"\d+", texto)]


def _agrupar_fragmentos(numeros, numeros_por_palpite):
    resto = len(numeros) % numeros_por_palpite
    if resto:
        raise ValueError(
            "O PDF contem um palpite incompleto: "
            f"foram encontradas {len(numeros)} dezenas, que nao podem ser "
            f"divididas em grupos de {numeros_por_palpite}."
        )

    return [
        numeros[inicio:inicio + numeros_por_palpite]
        for inicio in range(0, len(numeros), numeros_por_palpite)
    ]


def _agrupar_linhas(linhas, numeros_por_palpite):
    palpites = []
    fragmentos = []

    for linha in linhas:
        numeros = _extrair_inteiros(linha)
        if not numeros:
            continue

        # Formato antigo: uma linha do PDF ja representa um palpite completo.
        # A quantidade pode variar (por exemplo, 40 dezenas), por isso ela e
        # detectada pela propria linha em vez de usar o tamanho do modelo novo.
        if MINIMO_DEZENAS_POR_PALPITE <= len(numeros) <= MAXIMO_DEZENAS_POR_PALPITE:
            if fragmentos:
                palpites.extend(_agrupar_fragmentos(
                    fragmentos, numeros_por_palpite))
                fragmentos = []
            palpites.append(numeros)
        else:
            # Formato novo: o PDF grava uma (ou poucas) dezenas por linha.
            fragmentos.extend(numeros)

    if fragmentos:
        palpites.extend(_agrupar_fragmentos(fragmentos, numeros_por_palpite))

    return palpites


def extrair_numeros_de_pdf(
        pdf_path, numeros_por_palpite=NUMEROS_POR_PALPITE_PADRAO):
    if numeros_por_palpite <= 0:
        raise ValueError("A quantidade de dezenas por palpite deve ser positiva.")

    reader = PdfReader(pdf_path)
    palpites = []

    for numero_pagina, page in enumerate(reader.pages, start=1):
        texto = page.extract_text() or ""
        try:
            palpites.extend(_agrupar_linhas(
                texto.splitlines(), numeros_por_palpite))
        except ValueError as erro:
            raise ValueError(f"Pagina {numero_pagina}: {erro}") from erro

    if not palpites:
        raise ValueError("Nenhuma dezena foi encontrada no PDF.")

    return palpites
