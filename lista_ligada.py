class No:
    def __init__(self, valor):
        self.valor = valor
        self.anterior = None
        self.proximo = None

class ListaLigada:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def esta_vazia_0057(self):
        return self.tamanho == 0

    def inserir_inicio_0057(self, valor):
        novo = No(valor)
        novo.proximo = self.inicio          # o novo no antigo primeiro
        if self.inicio is not None:
            self.inicio.anterior = novo     # o antigo primeiro aponta de volta
        else:
            self.fim = novo               
        self.inicio = novo                  # o novo vira o primeiro
        self.tamanho += 1

    def inserir_fim_0057(self, valor):
        novo = No(valor)
        novo.anterior = self.fim            # engata o novo no antigo ultimo
        if self.fim is not None:
            self.fim.proximo = novo         # o antigo ultimo aponta para o novo
        else:
            self.inicio = novo              # lista vazia: o novo tambem e o primeiro
        self.fim = novo
        self.tamanho += 1

    def remover_inicio_0057(self):
        if self.inicio is None:
            return None
        removido = self.inicio
        self.inicio = removido.proximo      # o segundo vira o primeiro
        if self.inicio is not None:
            self.inicio.anterior = None     # o novo primeiro nao tem ninguem atras
        else:
            self.fim = None                 # a lista ficou vazia
        removido.proximo = None
        self.tamanho -= 1
        return removido.valor

    def remover_fim_0057(self):
        if self.fim is None:
            return None
        removido = self.fim
        self.fim = removido.anterior        # o penultimo vira o ultimo
        if self.fim is not None:
            self.fim.proximo = None         # o novo ultimo nao tem ninguem na frente
        else:
            self.inicio = None              # a lista ficou vazia
        removido.anterior = None
        self.tamanho -= 1
        return removido.valor

    def buscar_0057(self, valor):
        atual = self.inicio
        while atual is not None:
            if atual.valor == valor:
                return True
            atual = atual.proximo
        return False
    
    def remover_valor_0057(self, valor):
        # remove a PRIMEIRA ocorrencia do valor; devolve True se removeu
        atual = self.inicio
        while atual is not None and atual.valor != valor:
            atual = atual.proximo
        if atual is None:
            return False
        if atual.anterior is not None:
            atual.anterior.proximo = atual.proximo
        else:
            self.inicio = atual.proximo     # era o primeiro
        if atual.proximo is not None:
            atual.proximo.anterior = atual.anterior
        else:
            self.fim = atual.anterior       # era o ultimo
        atual.anterior = None
        atual.proximo = None
        self.tamanho -= 1
        return True

    def liberar_0057(self):
        # desfaz todas as ligacoes e zera a lista
        atual = self.inicio
        while atual is not None:
            seguinte = atual.proximo
            atual.anterior = None
            atual.proximo = None
            atual = seguinte
        self.inicio = None
        self.fim = None
        self.tamanho = 0
    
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

print("Removeu:", lista.remover_inicio_0057())
lista.mostrar_0057()

lista.remover_inicio_0057()
lista.remover_inicio_0057()
lista.mostrar_0057()
print("fim:", lista.fim)