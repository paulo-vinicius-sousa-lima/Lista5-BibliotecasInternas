import re

OPERADORES = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
    '/': lambda a, b: a / b if b != 0 else float('nan')
}

def avaliar(expressao):
    tokens = re.findall(r'\d+\.?\d*|[\+\-\*\/\(\)]', expressao)
    pos = 0

    def parse_expressao():
        nonlocal pos
        resultado = parse_termo()
        while pos < len(tokens) and tokens[pos] in ('+', '-'):
            op = tokens[pos]
            pos += 1
            proximo_valor = parse_termo()
            resultado = OPERADORES[op](resultado, proximo_valor)
        return resultado

    def parse_termo():
        nonlocal pos
        resultado = parse_fator()
        while pos < len(tokens) and tokens[pos] in ('*', '/'):
            op = tokens[pos]
            pos += 1
            proximo_valor = parse_fator()
            resultado = OPERADORES[op](resultado, proximo_valor)
        return resultado

    def parse_fator():
        nonlocal pos

        if pos >= len(tokens):
            raise ValueError("Expressao incompleta")

        token = tokens[pos]

        if token in ('+', '-'):
            op = token
            pos += 1
            valor = parse_fator()

            return valor if op == '+' else -valor

        if token == '(':
            pos += 1
            resultado = parse_expressao()

            if pos < len(tokens) and tokens[pos] == ')':
                pos += 1
                return resultado

            raise ValueError("Parenteses nao fechado")

        pos += 1

        try:
            return float(token)
        except ValueError:
            raise ValueError(f"Token invalido: {token}")

    try:
        resultado_final = parse_expressao()
        if pos < len(tokens):
            raise ValueError("Erro de sintaxe proximo a " + tokens[pos])
        return resultado_final
    except Exception as e:
        return f"Erro: {e}"

if __name__ == "__main__":
    testes = [
        "3 + 5 * (2 -8)",
        "10 / (2 + 3)",
        "5 + + 5",
        "5 * -2",
        "-5 + 3",
        "(2 +2 - (9 - 1", 
        "(2 + 3",
        "2 + "      
    ]
    
    for ex in testes:
        print(f"Expressao: {ex} | Resultado: {avaliar(ex)}")