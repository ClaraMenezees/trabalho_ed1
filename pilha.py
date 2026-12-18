from lista_ligada import ListaLigada


class Pilha:
    def __init__(self):
        self._lista = ListaLigada()     
    def empilhar_0057(self, valor):
        self._lista.inserir_inicio_0057(valor)

    def desempilhar_0057(self):
        return self._lista.remover_inicio_0057()

    def topo_0057(self):
        return self._lista.espiar_inicio_0057()

    def esta_vazia_0057(self):
        return self._lista.esta_vazia_0057()

    def tamanho_0057(self):
        return self._lista.tamanho

    def mostrar_0057(self):
        self._lista.mostrar_0057()