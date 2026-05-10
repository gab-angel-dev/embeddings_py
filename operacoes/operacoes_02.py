from operacoes.operacoes_01 import produto_vetorial, produto_misto, produto_escalar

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

def angulo_cosseno(v1: list, v2: list) -> float:
    # Calcula o cosseno do angulo entre dois vetores
    # cos(θ) = (v1 · v2) / (|v1| × |v2|)

    escalar_resultante = produto_escalar(v1, v2)
    modulo_v1, modulo_v2 = modulo_vetor(v1), modulo_vetor(v2)

    if modulo_v1 == 0 or modulo_v2 == 0:
        return 0.0
    
    cos = (escalar_resultante) / (modulo_v1 * modulo_v2)

    return cos

    




if __name__ == "__main__":
    print(modulo_vetor([0, 4, 3]))
    print(area_paralelogramo([1, 2, 0], [0, 3, 1]))
    print(area_triangulo([1, 2, 0], [0, 3, 1]))
    print(volume_paralelogramo([1, 2, 0], [0, 3, 1], [3, 7, -3]))
    print(angulo_cosseno([2, 1, -1], [1, -1, -2]))