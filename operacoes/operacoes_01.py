def vetor(A: list, B: list) -> list:
    # Calcula um vetor através de dois pontos. Vetor retornado: AB
    # Vetor AB = B - A 

    AB = []

    for i in range(len(A)):
        num = B[i] - A[i]
        AB.append(num)
    
    return AB

def soma(v1: list, v2: list) -> list:
    # Fazer a soma de vetores 
    result = []

    for i in range(len(v1)):
        sum = v1[i] + v2[i]
        result.append(sum)

    return result

def subtracao(v1: list, v2: list) -> list:
    # Faz a subtração entre dois vetores

    result = []

    for i in range(len(v1)):
        sub = v1[i] - v2[i]
        result.append(sub)

    return result

def multiplicacao_por_constante(v1: list, k: float) -> list:
    # Multiplicação por uma constante k
    # k(x, y, z)

    result = []

    for i in range(len(v1)):
        num = k * v1[i]
        result.append(num)

    return result


def produto_escalar(v1: list, v2: list) -> float:
    # Prudto escalar entre dois vetores
    # Retorna um numero 

    valores = []

    for i in range(len(v1)):
        num = v1[i] * v2[i]
        valores.append(num)

    result = sum(valores)

    return round(result, 1)

def produto_vetorial(v1: list, v2: list) -> list:
    # Calculo de matriz, produto vetorial entre dois vetores
    # i, j, k são vetores canônicos
    
    matriz = [v1, v2] 

    i = 0 
    j = 0
    k = 0
    
    num1_i = matriz[0][1] * matriz[1][2]
    num2_i= matriz[0][2] * matriz[1][1]
    i = num1_i - num2_i

    num1_j = matriz[0][0] * matriz[1][2]
    num2_j = matriz[0][2] * matriz[1][0]
    j = -(num1_j - num2_j)

    num1_z = matriz[0][0] * matriz[1][1]
    num2_z = matriz[0][1] * matriz[1][0]
    k = num1_z - num2_z

    result = [i, j, k]

    return result


def produto_misto(v1: list, v2: list, v3: list) -> float:
    # Calculo o produto misto entre 3 vetores, que pode ser escrito como: v1 * (v2 x v3)

    vetor_resultante = produto_vetorial(v2, v3)

    result = produto_escalar(v1, vetor_resultante)

    return result



