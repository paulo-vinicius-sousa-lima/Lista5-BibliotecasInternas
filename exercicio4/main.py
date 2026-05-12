from jogo.dados import lancar_dado
from jogo.eventos import GerenciadorEventos

def evento_sorte():
    print("EVENTO DISPARADO: Grande Sorte! Voce ganhou um bonus.")

def evento_azar():
    print("EVENTO DISPARADO: Que azar! Voce perdeu uma jogada.")

def evento_comum():
    print("EVENTO DISPARADO: Nada de especial aconteceu.")

def main():
    gerenciador = GerenciadorEventos()

    gerenciador.registrar_evento(6, evento_sorte)
    gerenciador.registrar_evento(1, evento_azar)
    gerenciador.registrar_evento(3, evento_comum)

    print("--- Simulador de Dados Iniciado ---")
    
    for i in range(1, 4):
        resultado = lancar_dado()
        print(f"\nLancamento {i}: O dado caiu em {resultado}")
        gerenciador.disparar(resultado)

if __name__ == "__main__":
    main()