from lista_ligada import ListaLigada


class Deque:
    def __init__(self):
        self._lista = ListaLigada()

    def inserir_frente_0057(self, valor):
        self._lista.inserir_inicio_0057(valor)

    def inserir_tras_0057(self, valor):
        self._lista.inserir_fim_0057(valor)

    def remover_frente_0057(self):
        return self._lista.remover_inicio_0057()

    def remover_tras_0057(self):
        return self._lista.remover_fim_0057()

    def esta_vazio_0057(self):
        return self._lista.esta_vazia_0057()

    def tamanho_0057(self):
        return self._lista.tamanho

    def mostrar_0057(self):
        self._lista.mostrar_0057()