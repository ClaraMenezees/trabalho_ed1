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

    def inserir_fim_0057(self, valor):
        novo = No(valor)
        if self.fim is None:          # lista vazia
            self.inicio = novo
            self.fim = novo
        else:
            self.fim.proximo = novo   # novo no último vagão
            self.fim = novo           # novo passa a ser o último
        self.tamanho += 1

    def mostrar_0057(self):
        atual = self.inicio
        while atual is not None:
            print(atual.valor, end=" -> ")
            atual = atual.proximo
        print("None | tamanho:", self.tamanho)


#teste
lista = ListaLigada()
lista.inserir_inicio_0057(10)
lista.inserir_inicio_0057(15)
lista.inserir_fim_0057(17)
lista.mostrar_0057()