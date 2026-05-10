from operacoes.operacoes_01 import produto_escalar, produto_misto

def verificar_paralelismo(v1: list, v2: list) -> bool:
    # Verifica se dois vetores são paralelos
    # Para v1 e v2 serem paralelos eles precisam ser multiplos escalares um do outro
    
    valores_k = []

    for i in range(len(v1)):
        if 0 in v1 or 0 in v2:
            k = 0
        else:
            k = v1[i] / v2[i]
        valores_k.append(k)
    if len(valores_k) == 2:
        if valores_k[0] == valores_k[1]:
            return True
        else:
            return False
    elif len(valores_k) == 3:
        if valores_k[0] == valores_k[1] == valores_k[2]:
            return True
        else:
            return False



def verificar_ortogonalidade(v1: list, v2: list) -> bool:
    # Verifica se dois vetores são ortogonais, ou seja, seu produto escalar é 0

    result = produto_escalar(v1=v1, v2=v2)

    if int(result) == 0:
        return True
    else:
        return False



def verificar_coplanaridade(v1: list, v2: list, v3: list) -> float:
    # Verifica se 3 vetores são coplanares, ou seja, se seu produto misto é igual a zero

    result = produto_misto(v1, v2, v3)

    if int(result) == 0:
        return True
    else: 
        return False



if __name__ == "__main__":
    print(verificar_paralelismo([2, 4, 6], [1, 2, 3]))
    print(verificar_ortogonalidade([1, 2, -1], [3, -1, 1]))
    print(verificar_coplanaridade([1, 0, 0], [0, 1, 0], [1, 1, 0]))