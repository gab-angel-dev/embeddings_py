from operacoes.operacoes_01 import produto_vetorial, produto_misto

def modulo_vetor(vetor: list) -> float:
    # O módulo de um vetor é a raiz quadrada da soma dos quadrados de x, y, z: 

    soma_termos = 0

    for i in range(len(vetor)):
        termo = vetor[i] **2
        soma_termos += termo
    
    result = (soma_termos) ** (1/2)

    return round(result, 2)

def area_paralelogramo(v1: list, v2: list) -> float:
    # É o modulo do produto vetorial entre dois vetores
    
    vetor_resultante = produto_vetorial(v1, v2)

    result = modulo_vetor(vetor_resultante)

    return result

def area_triangulo(v1: list, v2: list) -> float:
    # É o modulo do produto vetorial entre dois vetores dividido por 2

    vetor_resultante = produto_vetorial(v1, v2)

    result = modulo_vetor(vetor_resultante) / 2

    return result

def volume_paralelogramo(v1: list, v2: list, v3: list) -> float:
    # É o módulo do produto misto
    
    result = produto_misto(v1, v2, v3)

    if result < 0:
        result *= -1
        return result
    else:
        return result

def angulo_vetores():
    ...




if __name__ == "__main__":
    print(modulo_vetor([0, 4, 3]))
    print(area_paralelogramo([1, 2, 0], [0, 3, 1]))
    print(area_triangulo([1, 2, 0], [0, 3, 1]))
    print(volume_paralelogramo([1, 2, 0], [0, 3, 1], [3, 7, -3]))