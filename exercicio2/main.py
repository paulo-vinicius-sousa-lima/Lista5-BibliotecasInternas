import os
from estatistica.leitor import ler_csv
from estatistica.analise import estatisticas

diretorio_atual = os.path.dirname(os.path.abspath(__file__))
caminho_csv = os.path.join(diretorio_atual, "vendas.csv")
dados = ler_csv(caminho_csv)
res = estatisticas(dados, "valor")

print(f"\n--- Estatisticas da coluna 'valor' ---")
print(f"Media:  R$ {res['media']:>10.2f}")
print(f"Minimo: R$ {res['minimo']:>10.2f}")
print(f"Maximo: R$ {res['maximo']:>10.2f}")
print(f"Total:  R$ {res['total']:>10.2f}")
