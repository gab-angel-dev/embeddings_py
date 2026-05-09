# Embeddings padronizados com 26 dimensões, uma pra cada letra do alfabeto

def gerar_embeddings(text: str) -> list:
    embedding = [
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ,0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ,0, 0
    ]

    alfabeto = [
        'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
        'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]
    
    for i, letra in enumerate(alfabeto):
        for l in text:
            if letra == l:
                embedding[i] += 1


    return embedding


if __name__ == '__main__':
    texto = input('Digite um texto: ')
    print(gerar_embeddings(texto))