"""
Módulo: lista.py
Contexto: Playlist de Músicas (Inserção e Remoção por Posição/Índice)
Implementações: Array Dinâmico e Lista Encadeada
"""

class ListaArray:
    def __init__(self):
        self.capacidade = 4
        self.dados = [None] * self.capacidade
        self.tamanho = 0  # Quantidade de elementos inseridos

    def adicionar(self, musica, posicao=None):
        """Insere uma música em uma posição específica (ou no fim se omitido)"""
        if posicao is None:
            posicao = self.tamanho

        # Garante que a posição é válida
        if posicao < 0 or posicao > self.tamanho:
            return False

        if self.tamanho == self.capacidade:
            self.aumentar_capacidade()

        # Desloca os elementos para a direita para abrir espaço
        for i in range(self.tamanho, posicao, -1):
            self.dados[i] = self.dados[i - 1]

        self.dados[posicao] = musica
        self.tamanho += 1
        return True

    def remover(self, posicao=None):
        """Remove a música de uma posição específica (ou do fim se omitido)"""
        if posicao is None:
            posicao = self.tamanho - 1

        if posicao < 0 or posicao >= self.tamanho:
            return None

        musica_removida = self.dados[posicao]

        # Desloca os elementos da direita para a esquerda para fechar o buraco
        for i in range(posicao, self.tamanho - 1):
            self.dados[i] = self.dados[i + 1]

        self.dados[self.tamanho - 1] = None
        self.tamanho -= 1

        # Diminui o tamanho físico se ocioso
        if self.tamanho > 0 and self.tamanho <= self.capacidade // 4:
            self.diminuir_capacidade()

        return musica_removida

    def aumentar_capacidade(self):
        nova_capacidade = self.capacidade * 2
        novo_vetor = [None] * nova_capacidade
        for i in range(self.tamanho):
            novo_vetor[i] = self.dados[i]
        self.dados = novo_vetor
        self.capacidade = nova_capacidade

    def diminuir_capacidade(self):
        nova_capacidade = max(4, self.capacidade // 2)
        if nova_capacidade != self.capacidade:
            novo_vetor = [None] * nova_capacidade
            for i in range(self.tamanho):
                novo_vetor[i] = self.dados[i]
            self.dados = novo_vetor
            self.capacidade = nova_capacidade


class No:
    def __init__(self, musica):
        self.musica = musica
        self.proximo = None

class ListaLinkedList:
    def __init__(self):
        self.inicio = None
        self.tamanho = 0

    def adicionar(self, musica, posicao=None):
        """Insere uma música caminhando até a posição estipulada"""
        if posicao is None:
            posicao = self.tamanho

        if posicao < 0 or posicao > self.tamanho:
            return False

        novo_no = No(musica)

        if posicao == 0:
            novo_no.proximo = self.inicio
            self.inicio = novo_no
        else:
            # Caminha até o nó anterior à posição de inserção
            atual = self.inicio
            for _ in range(posicao - 1):
                atual = atual.proximo
            
            novo_no.proximo = atual.proximo
            atual.proximo = novo_no

        self.tamanho += 1
        return True

    def remover(self, posicao=None):
        """Remove a música de uma posição específica caminhando até ela"""
        if posicao is None:
            posicao = self.tamanho - 1

        if posicao < 0 or posicao >= self.tamanho or self.inicio is None:
            return None

        if posicao == 0:
            removido = self.inicio
            self.inicio = self.inicio.proximo
        else:
            atual = self.inicio
            for _ in range(posicao - 1):
                atual = atual.proximo
            
            removido = atual.proximo
            if removido is not None:
                atual.proximo = removido.proximo

        self.tamanho -= 1
        return removido.musica if removido else None




# -- Interfaces para a Lista em Array --
def array_adicionar_n_elementos(n):
    l = ListaArray()
    # Para testar o pior cenário (inserção no início), forçamos a inserção na posição 0
    for i in range(n):
        l.adicionar(f"Musica_{i}", posicao=0)

def array_remover_n_elementos(n):
    l = ListaArray()
    for i in range(n):
        l.adicionar(f"Musica_{i}")
    # Remove do início sucessivamente (força deslocamento O(n))
    for _ in range(n):
        l.remover(posicao=0)

def array_aumentar_tamanho_n(n):
    l = ListaArray()
    for i in range(n):
        l.adicionar(f"Musica_{i}")

def array_diminuir_tamanho_n(n):
    l = ListaArray()
    for i in range(n):
        l.adicionar(f"Musica_{i}")
    for _ in range(n):
        l.remover()


# -- Interfaces para a Lista em Lista Encadeada --
def linkedlist_adicionar_n_elementos(n):
    l = ListaLinkedList()
    # Adicionar no fim da lista encadeada sem ponteiro para o fim força O(n) de busca por elemento
    for i in range(n):
        l.adicionar(f"Musica_{i}")

def linkedlist_remover_n_elementos(n):
    l = ListaLinkedList()
    for i in range(n):
        l.adicionar(f"Musica_{i}")
    # Remove do fim (força percorrer toda a lista para achar o penúltimo nó)
    for _ in range(n):
        l.remover()

def linkedlist_aumentar_tamanho_n(n):
    pass

def linkedlist_diminuir_tamanho_n(n):
    pass