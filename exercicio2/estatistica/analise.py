def estatisticas(dados, campo):
    if not dados:
        return {}

    valores = [item[campo] for item in dados if isinstance(item.get(campo), (int, float))]

    if not valores:
        return {"erro": "Nenhum dado numerico encontrado neste campo."}

    total = sum(valores)

    return {
        "media": total / len(valores),
        "minimo": min(valores),
        "maximo": max(valores),
        "total": total,
        "quantidade": len(valores)
    }