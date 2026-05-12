class GerenciadorEventos:
    def __init__(self):
        self._eventos = {}

    def registrar_evento(self, resultado, funcao):
        """Associa uma funcao a um resultado especifico do dado."""
        if resultado not in self._eventos:
            self._eventos[resultado] = []
        self._eventos[resultado].append(funcao)

    def disparar(self, resultado):
        """Executa todas as funcoes registradas para o resultado obtido."""
        if resultado in self._eventos:
            for funcao in self._eventos[resultado]:
                funcao()
        else:
            print(f"O resultado {resultado} nao possui eventos associados.")