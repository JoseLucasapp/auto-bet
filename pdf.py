from PyPDF2 import PdfReader


def extrair_numeros_de_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    todos_arrays = []

    for page in reader.pages:
        linhas = page.extract_text().splitlines()
        for linha in linhas:
            numeros = list(map(int, linha.split()))
            if len(numeros) > 0:
                todos_arrays.append(numeros)

    return todos_arrays
