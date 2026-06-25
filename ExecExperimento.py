"""
Código para análise empírica matemática
"""
import time
import os
import sys

# Importações dos módulos que você irá implementar
# Certifique-se de que cada módulo possui as funções descritas abaixo
try:
    import pilha
    import fila
    import lista
except ImportError as e:
    print(f"Aviso: Certifique-se de que os arquivos fila.py, pilha.py e lista.py existem. Erro: {e}")

def medirTempo(modulo, operacao, n):
    inicio = time.perf_counter()
    
    # Define se estamos rodando a versão Array ou LinkedList do módulo
    tipo = "array" if "Array" in nome_da_estrutura else "linkedlist"
    nome_funcao = f"{tipo}_{operacao}_n_elementos" if operacao in ["adicionar", "remover"] else f"{tipo}_{operacao}_tamanho_n"
    
    func = getattr(modulo, nome_funcao, None)
    if func:
        func(n)
        
    fim = time.perf_counter()
    return (fim - inicio) * 1000

def salvaResultado(nome_grafico, n_maximo, resultados):
    """
    Salva os resultados no formato exato esperado pelo PlotaGrafico.py:
    Primeira linha: Nome-da-Curva;N_Maximo
    Próximas linhas: Valores de tempo (float)
    """
    os.makedirs('resultados', exist_ok=True)
    caminhoArquivo = os.path.join('resultados', f'{nome_grafico}.res')
    
    with open(caminhoArquivo, 'w', encoding='utf-8') as arquivo:
        arquivo.write(f'{nome_grafico};{n_maximo}\n')
        for tempo in resultados:
            arquivo.write(f"{tempo:.6f}\n")
            
    print(f"-> Arquivo de resultados salvo em: {caminhoArquivo}")

def executaExperimento(nome_estrutura, funcao_modulo, operacao, n_maximo): 
    """
    Executa o experimento variando o tamanho da entrada de 1 até n_maximo.
    """
    resultados = []
    identificador_curva = f"{nome_estrutura}-{operacao.capitalize()}"
    
    print(f"\nIniciando Experimento para {identificador_curva}...")
    
    for i in range(1, n_maximo + 1):
        # Feedback visual para o usuário não achar que o programa travou
        if i % max(1, n_maximo // 10) == 0:
            print(f"Progresso: {int((i/n_maximo)*100)}% (n = {i})")
            
        tempo = medirTempo(funcao_modulo, operacao, i)
        resultados.append(tempo)
        
    salvaResultado(identificador_curva, n_maximo, resultados)
    print(f"Finalizado com sucesso!")

if __name__ == "__main__":
    estruturas_nomes = [
        "Fila Array", "Fila LinkedList", 
        "Pilha Array", "Pilha LinkedList", 
        "Lista Array", "Lista LinkedList"
    ]
    
    # Mapeia a escolha para o módulo importado correspondente
    modulos = {
        1: sys.modules.get('fila'),
        2: sys.modules.get('fila'),
        3: sys.modules.get('pilha'),
        4: sys.modules.get('pilha'),
        5: sys.modules.get('lista'),
        6: sys.modules.get('lista')
    }
    
    operacoes = ["adicionar", "remover", "aumentar", "diminuir"]

    print("=== SISTEMA DE ANÁLISE EMPÍRICA DE ESTRUTURAS DE DADOS ===")
    for i, nome in enumerate(estruturas_nomes, start=1):
        print(f'[{i}] -> {nome}')
        
    opcao = int(input('\nEscolha qual estrutura quer executar (ou 0 para sair): '))
    
    if 0 < opcao <= len(estruturas_nomes):
        modulo_escolhido = modulos[opcao]
        nome_da_estrutura = estruturas_nomes[opcao-1].replace(" ", "-")
        
        if modulo_escolhido is None:
            print("Erro: O módulo correspondente não foi importado corretamente.")
            sys.exit(1)
            
        n_maximo = int(input('Informe o valor máximo da entrada (n): '))
        
        print("\nEscolha qual operação deseja testar:")
        print("[1] Adicionar elemento")
        print("[2] Remover elemento")
        print("[3] Aumentar tamanho físico (Apenas para as baseadas em Array)")
        print("[4] Diminuir tamanho físico (Apenas para as baseadas em Array)")
        print("[5] Executar TODAS as operações em sequência")
        
        op_escolha = int(input('Opção: '))
        
        if 1 <= op_escolha <= 4:
            operacao_selecionada = operacoes[op_escolha - 1]
            executaExperimento(nome_da_estrutura, modulo_escolhido, operacao_selecionada, n_maximo)
        elif op_escolha == 5:
            # Roda todas de uma vez para poupar tempo
            ops_para_rodar = operacoes if "Array" in nome_da_estrutura else ["adicionar", "remover"]
            for op in ops_para_rodar:
                executaExperimento(nome_da_estrutura, modulo_escolhido, op, n_maximo)
    else:
        print("Programa finalizado.")