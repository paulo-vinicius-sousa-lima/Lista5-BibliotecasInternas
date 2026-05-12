import re

texto = input("Digite um texto: ")

padrao_email = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
padrao_telefone = r"\(\d{2}\)\d{4,5}-\d{4}"

emails = re.findall(padrao_email, texto)
telefones = re.findall(padrao_telefone, texto)

texto_limpo = re.sub(r"\s+", " ", texto).strip()

print(f"Emails     : {emails}")
print(f"Telefones  : {telefones}")
print(f"Texto limpo: {texto_limpo}")
