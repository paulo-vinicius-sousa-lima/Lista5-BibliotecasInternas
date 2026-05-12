from datetime import datetime

primeira_data = input("Digite a primeira data: ")
segunda_data = input("Digite a segunda data: ")

try:
    objeto_primeira_data = datetime.strptime(primeira_data, "%d/%m/%Y") #01/01/2026
    objeto_segunda_data = datetime.strptime(segunda_data, "%d/%m/%Y") #01/01/2027

    diferenca_dias = abs(objeto_segunda_data - objeto_primeira_data)
    total_dias = diferenca_dias.days

    diferenca_semanas = total_dias // 7
    dias_fora_das_semanas = total_dias % 7

    if objeto_primeira_data > objeto_segunda_data:
        data_maior = primeira_data
    elif objeto_segunda_data > objeto_primeira_data:
        data_maior = segunda_data
    else:
        data_maior = "As datas sao iguais"

    print(f"Diferenca em dias: {total_dias} dias.")
    print(f"Diferenca em semanas: {diferenca_semanas} semanas e {dias_fora_das_semanas} dias.")
    print(f"Data maior: {data_maior}")

except ValueError:
    print("Erro: Por favor, digite a data no formato DD/MM/AAAA.")
