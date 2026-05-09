from operacoes.operacoes_01 import produto_escalar

def calcular_similaridade(lista_v: list, v: list, texto: list):
    results = []

    for i in range(len(lista_v)):
        p_escalar = produto_escalar(lista_v[i], v)
        results.append(p_escalar)

    maior = max(results)

    for i, result in enumerate(results):
        if result == maior:

            message = f'''
            O vetor mais similar foi: {lista_v[i]}
            Texto correspondente: {texto[i]} 
            Produto Escalar: {result}
            '''

            return message



if __name__ == '__main__':

    quant_dimensoes = int(input("Quantidade de dimensões: "))

    vetores = [] 
    vetor = []

    while True:

        lista = []

        for i in range(1, quant_dimensoes + 1):

            print(f'Dimensão {i}: ', end='')
            lista.append(int(input()))

        vetores.append(lista)
        
        continuar = input('Deseja continuar? s/n  ')
        if continuar == 'n':
            print('Agora um vetor para comparar similaridade:')
            for i in range(1, quant_dimensoes + 1):
                print(f'Dimensão {i}: ', end='')
                vetor.append(int(input()))
            break

    print(vetores)
    print(vetor)

    
    result = calcular_similaridade(vetores, vetor)
    print(result)