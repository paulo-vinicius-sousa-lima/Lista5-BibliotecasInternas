import zipfile
import os
import glob

def criar_backup_txt(diretorio_alvo=os.getcwd()):
    nome_zip = "backup.zip"
    
    arquivos_txt = glob.glob(os.path.join(diretorio_alvo, "*.txt"))
    
    if not arquivos_txt:
        print("Nenhum arquivo .txt encontrado.")
        return

    relatorio = []

    with zipfile.ZipFile(nome_zip, 'w', zipfile.ZIP_DEFLATED) as zip_f:
        for arquivo in arquivos_txt:
            tamanho_original = os.path.getsize(arquivo)
            
            zip_f.write(arquivo, os.path.basename(arquivo))
            
            info_zip = zip_f.getinfo(os.path.basename(arquivo))
            tamanho_comprimido = info_zip.compress_size
            
            relatorio.append({
                "nome": os.path.basename(arquivo),
                "original": tamanho_original,
                "comprimido": tamanho_comprimido
            })

    print(f"{'Arquivo':<30} | {'Original (bytes)':<25} | {'Comprimido (bytes)':<20}")
    print("-" * 85)
    for item in relatorio:
        print(f"{item['nome']:<30} | {item['original']:<25} | {item['comprimido']:<25}")
    
    print(f"\nBackup concluido com sucesso em: {nome_zip}")

if __name__ == "__main__":
    criar_backup_txt()