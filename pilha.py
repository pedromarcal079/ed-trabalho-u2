"""
Módulo: pilha.py
Contexto: Sistema de Desfazer (Undo) para Editor de Texto
Implementações: Array Dinâmico e Lista Encadeada
"""

class PilhaArray:
    def __init__(self):
        self.capacidade = 4  # Tamanho físico inicial
        self.dados = [None] * self.capacidade
        self.topo = -1       # Índice do elemento no topo (-1 significa vazia)

    def adicionar(self, acao):
        """Empilha uma ação (Push)"""
        if self.topo + 1 == self.capacidade:
            self.aumentar_capacidade()
        
        self.topo += 1
        self.dados[self.topo] = acao

    def remover(self):
        """Desempilha uma ação (Pop)"""
        if self.topo == -1:
            return None
        
        acao = self.dados[self.topo]
        self.dados[self.topo] = None
        self.topo -= 1

        # Reduz o tamanho físico se estiver usando apenas 25% da capacidade
        if self.topo + 1 > 0 and (self.topo + 1) <= self.capacidade // 4:
            self.diminuir_capacidade()
            
        return acao

    def aumentar_capacidade(self):
        """Dobra o tamanho do vetor físico (Estrutura de Dados)"""
        nova_capacidade = self.capacidade * 2
        novo_vetor = [None] * nova_capacidade
        for i in range(self.topo + 1):
            novo_vetor[i] = self.dados[i]
        self.dados = novo_vetor
        self.capacidade = nova_capacidade

    def diminuir_capacidade(self):
        """Reduz a capacidade física pela metade se ociosa"""
        nova_capacidade = max(4, self.capacidade // 2)
        if nova_capacidade != self.capacidade:
            novo_vetor = [None] * nova_capacidade
            for i in range(self.topo + 1):
                novo_vetor[i] = self.dados[i]
            self.dados = novo_vetor
            self.capacidade = nova_capacidade


class No:
    def __init__(self, acao):
        self.acao = acao
        self.proximo = None

class PilhaLinkedList:
    def __init__(self):
        self.topo = None  # Ponteiro para o nó no topo da pilha

    def adicionar(self, acao):
        """Empilha uma ação (Push) - Alocação dinâmica de nó"""
        novo_no = No(acao)
        novo_no.proximo = self.topo
        self.topo = novo_no

    def remover(self):
        """Desempilha uma ação (Pop)"""
        if self.topo is None:
            return None
        
        removido = self.topo
        self.topo = self.topo.proximo
        return removido.acao



# -- Interfaces para a Pilha em Array --
def array_adicionar_n_elementos(n):
    p = PilhaArray()
    for i in range(n):
        p.adicionar(f"Digitou caractere {i}")

def array_remover_n_elementos(n):
    p = PilhaArray()
    # Primeiro preenche para depois medir a remoção de n elementos
    for i in range(n):
        p.adicionar(f"Digitou caractere {i}")
    # Medição do esvaziamento
    for _ in range(n):
        p.remover()

def array_aumentar_tamanho_n(n):
    p = PilhaArray()
    # Força a expansão do vetor físico consecutivas vezes
    for i in range(n):
        p.adicionar(f"Acao {i}")

def array_diminuir_tamanho_n(n):
    p = PilhaArray()
    for i in range(n):
        p.adicionar(f"Acao {i}")
    # Força as reduções de tamanho físico consecutivas
    for _ in range(n):
        p.remover()


# -- Interfaces para a Pilha em Lista Encadeada --
def linkedlist_adicionar_n_elementos(n):
    p = PilhaLinkedList()
    for i in range(n):
        p.adicionar(f"Digitou caractere {i}")

def linkedlist_remover_n_elementos(n):
    p = PilhaLinkedList()
    for i in range(n):
        p.adicionar(f"Digitou caractere {i}")
    for _ in range(n):
        p.remover()

# Lista Ligada não possui redimensionamento físico, criamos dummy para não quebrar o script
def linkedlist_aumentar_tamanho_n(n):
    pass

def linkedlist_diminuir_tamanho_n(n):
    pass