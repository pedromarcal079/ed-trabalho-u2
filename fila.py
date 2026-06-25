"""
Módulo: fila.py
Contexto: Sistema de Fila de Impressão de Documentos (FIFO)
Implementações: Array Dinâmico (com deslocamento) e Lista Encadeada
"""

class FilaArray:
    def __init__(self):
        self.capacidade = 4
        self.dados = [None] * self.capacidade
        self.fim = -1  # Controla a última posição ocupada

    def adicionar(self, documento):
        """Insere um documento no fim da fila (Enqueue)"""
        if self.fim + 1 == self.capacidade:
            self.aumentar_capacidade()
        
        self.fim += 1
        self.dados[self.fim] = documento

    def remover(self):
        """Remove o primeiro documento da fila (Dequeue) com deslocamento O(n)"""
        if self.fim == -1:
            return None
        
        primeiro = self.dados[0]
        
        # Desloca todos os elementos para a esquerda
        for i in range(1, self.fim + 1):
            self.dados[i - 1] = self.dados[i]
        
        self.dados[self.fim] = None
        self.fim -= 1

        # Diminui o tamanho físico se estiver usando 25% ou menos da capacidade
        if self.fim + 1 > 0 and (self.fim + 1) <= self.capacidade // 4:
            self.diminuir_capacidade()
            
        return primeiro

    def aumentar_capacidade(self):
        """Dobra o tamanho do vetor físico"""
        nova_capacidade = self.capacidade * 2
        novo_vetor = [None] * nova_capacidade
        for i in range(self.fim + 1):
            novo_vetor[i] = self.dados[i]
        self.dados = novo_vetor
        self.capacidade = nova_capacidade

    def diminuir_capacidade(self):
        """Reduz a capacidade física pela metade se ociosa"""
        nova_capacidade = max(4, self.capacidade // 2)
        if nova_capacidade != self.capacidade:
            novo_vetor = [None] * nova_capacidade
            for i in range(self.fim + 1):
                novo_vetor[i] = self.dados[i]
            self.dados = novo_vetor
            self.capacidade = nova_capacidade


class No:
    def __init__(self, documento):
        self.documento = documento
        self.proximo = None

class FilaLinkedList:
    def __init__(self):
        self.inicio = None  # Ponteiro para o primeiro elemento (para remover)
        self.fim = None     # Ponteiro para o último elemento (para adicionar)

    def adicionar(self, documento):
        """Insere no fim da fila (Enqueue) - Custo O(1) com ponteiro fim"""
        novo_no = No(documento)
        if self.fim is None:
            self.inicio = novo_no
            self.fim = novo_no
        else:
            self.fim.proximo = novo_no
            self.fim = novo_no

    def remover(self):
        """Remove do início da fila (Dequeue) - Custo O(1)"""
        if self.inicio is None:
            return None
        
        removido = self.inicio
        self.inicio = self.inicio.proximo
        
        if self.inicio is None:
            self.fim = None
            
        return removido.documento



# -- Interfaces para a Fila em Array --
def array_adicionar_n_elementos(n):
    f = FilaArray()
    for i in range(n):
        f.adicionar(f"Documento_{i}.pdf")

def array_remover_n_elementos(n):
    f = FilaArray()
    for i in range(n):
        f.adicionar(f"Documento_{i}.pdf")
    # Mede o impacto do deslocamento sucessivo de n elementos
    for _ in range(n):
        f.remover()

def array_aumentar_tamanho_n(n):
    f = FilaArray()
    for i in range(n):
        f.adicionar(f"Documento_{i}.pdf")

def array_diminuir_tamanho_n(n):
    f = FilaArray()
    for i in range(n):
        f.adicionar(f"Documento_{i}.pdf")
    for _ in range(n):
        f.remover()


# -- Interfaces para a Fila em Lista Encadeada --
def linkedlist_adicionar_n_elementos(n):
    f = FilaLinkedList()
    for i in range(n):
        f.adicionar(f"Documento_{i}.pdf")

def linkedlist_remover_n_elementos(n):
    f = FilaLinkedList()
    for i in range(n):
        f.adicionar(f"Documento_{i}.pdf")
    for _ in range(n):
        f.remover()

# Lista Ligada não possui redimensionamento físico
def linkedlist_aumentar_tamanho_n(n):
    pass

def linkedlist_diminuir_tamanho_n(n):
    pass