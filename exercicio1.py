import os
from datetime import datetime

caminho = input("\nDigite o caminho: ")
conteudo = os.listdir(caminho)

print("\n--- Conteudo do caminho: ---")

contador = 1
total_arquivos = 0
total_pastas = 0
tamanho_total_arquivos = 0

for item in conteudo:
    if item.lower() == "desktop.ini": #Fiz isso pq esse arquivo oculto eh criado automaticamente pelo Windows q armazena a configuracao de personalizacao da pasta
        continue
    
    caminho_todo = os.path.join(caminho, item)
    tamanho = os.path.getsize(caminho_todo)
    timestamp = os.path.getmtime(caminho_todo)
    data_formatada = datetime.fromtimestamp(timestamp).strftime('%d/%m/%Y %H:%M:%S')

    if os.path.isfile(caminho_todo):
        print(f"{contador}. Nome do Arquivo: {item}")
        total_arquivos += 1
        tamanho_total_arquivos += tamanho
        print(f"Tamanho: {tamanho} bytes")
        print(f"Data de modificacao: {data_formatada}")
    else:
        print(f"{contador}. Nome da Pasta: {item}")
        total_pastas += 1

    contador += 1

print(f"\nTotal de arquivos: {total_arquivos}")
print(f"Total de pastas: {total_pastas}")
print(f"Tamanho total dos arquivos: {tamanho_total_arquivos} bytes")
