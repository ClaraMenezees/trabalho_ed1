from lista_ligada import ListaLigada


class Fila:
    def __init__(self):
        self._lista = ListaLigada()

    def enfileirar_0057(self, valor):
        self._lista.inserir_fim_0057(valor)

    def desenfileirar_0057(self):
        return self._lista.remover_inicio_0057()

    def esta_vazia_0057(self):
        return self._lista.esta_vazia_0057()

    def tamanho_0057(self):
        return self._lista.tamanho

    def mostrar_0057(self):
        self._lista.mostrar_0057()