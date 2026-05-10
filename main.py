from embeddings.gerar_embeddings import gerar_embeddings
from embeddings.similaridade_vetores import similaridade_cosseno



if __name__ == '__main__':

    textos = []
    vetores = [] 
    vetor = []

    while True:
        texto = input("Digite um texto: ").lower()
        textos.append(texto)
        vetores.append(gerar_embeddings(texto))

        
        continuar = input('Deseja continuar? s/n  ')
        if continuar == 'n':
            print('Agora um texto para comparar similaridade:')
            texto = input("Digite um texto: ").lower()
            vetor = gerar_embeddings(texto)
            break
    
    print(similaridade_cosseno(vetores, vetor, textos))


    