import csv

def ler_csv(caminho):
    dados = []
    try:
        with open(caminho, mode='r', encoding='utf-8') as ficheiro:
            leitor = csv.DictReader(ficheiro)
            for linha in leitor:
                for chave, valor in linha.items():
                    try:
                        if '.' in valor:
                            linha[chave] = float(valor)
                        else:
                            linha[chave] = int(valor)
                    except ValueError:
                        pass 
                dados.append(linha)
        return dados
    except FileNotFoundError:
        print(f"Erro: Arquivo {caminho} nao encontrado.")
        return []