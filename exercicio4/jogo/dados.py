import random

def lancar_dado(lados=6):
    """Simula o lancamento de um dado de 'n' lados."""
    return random.randint(1, lados)