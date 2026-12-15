class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None


class ListaLigada:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def inserir_inicio_0057(self, valor):
        novo = No(valor)
        novo.proximo = self.inicio
        self.inicio = novo
        if self.fim is None:
            self.fim = novo
        self.tamanho += 1


# teste
lista = ListaLigada()
lista.inserir_inicio_0057(10)
lista.inserir_inicio_0057(15)
print(lista.inicio.valor, lista.fim.valor, lista.tamanho)