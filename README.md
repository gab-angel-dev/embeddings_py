# 📐 Vetores & Embeddings — Projeto de Estudos

> Implementação do zero de operações vetoriais e um mini-sistema de busca por similaridade semântica, inspirado em como modelos de linguagem funcionam por baixo dos panos.

---

## 🧠 Motivação

Esse projeto nasceu de uma curiosidade: *como algoritmos de busca semântica realmente funcionam?*

Em vez de usar bibliotecas prontas como NumPy ou scikit-learn, decidi implementar tudo na mão — desde as operações básicas de vetores até um pipeline simplificado de embeddings com busca por similaridade. O objetivo foi aprender lógica de programação enquanto mergulhava em matemática aplicada à IA.

---

## 🗂️ Estrutura do Projeto

```
.
├── main.py                          # Ponto de entrada: pipeline de embeddings
├── embeddings/
│   ├── gerar_embeddings.py          # Geração de vetores a partir de texto
│   └── similaridade_vetores.py      # Busca por similaridade via produto escalar
├── operacoes/
│   ├── operacoes_01.py              # Operações fundamentais de vetores
│   ├── operacoes_02.py              # Módulo, áreas e volumes
│   └── verificacoes.py              # Paralelismo, ortogonalidade e coplanaridade
└── tests/
    └── test_soma.py                 # Testes (em progresso)
```

---

## ⚙️ Funcionalidades

### Operações Vetoriais (`operacoes/`)

| Função | Descrição |
|---|---|
| `vetor(A, B)` | Calcula o vetor AB a partir de dois pontos |
| `soma(v1, v2)` | Soma entre dois vetores |
| `subtracao(v1, v2)` | Subtração entre dois vetores |
| `multiplicacao_por_constante(v1, k)` | Escalonamento de vetor por constante |
| `produto_escalar(v1, v2)` | Produto escalar (retorna um escalar) |
| `produto_vetorial(v1, v2)` | Produto vetorial (retorna um vetor) |
| `produto_misto(v1, v2, v3)` | Produto misto entre três vetores |
| `modulo_vetor(v)` | Módulo (comprimento) de um vetor |
| `area_paralelogramo(v1, v2)` | Área do paralelogramo formado por dois vetores |
| `area_triangulo(v1, v2)` | Área do triângulo formado por dois vetores |
| `volume_paralelogramo(v1, v2, v3)` | Volume do paralelepípedo |

### Verificações (`operacoes/verificacoes.py`)

| Função | Descrição |
|---|---|
| `verificar_paralelismo(v1, v2)` | Verifica se dois vetores são paralelos |
| `verificar_ortogonalidade(v1, v2)` | Verifica se dois vetores são ortogonais |
| `verificar_coplanaridade(v1, v2, v3)` | Verifica se três vetores são coplanares |

### Pipeline de Embeddings (`embeddings/` + `main.py`)

Uma implementação minimalista que simula o conceito de embeddings textuais:

**1. Geração de Embeddings** — converte qualquer texto em um vetor de 26 dimensões, onde cada posição representa a frequência de uma letra do alfabeto.

**2. Busca por Similaridade** — compara vetores usando produto escalar para encontrar o texto mais similar a uma query.

```
Texto: "cachorro"  →  Embedding: [1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0]
                                   a  b  c  d  e  f  g  h  i  j  k  l  m  n  o  p  q  r  s  t  u  v  w  x  y  z
```

---

## 🚀 Como Usar

**Pré-requisito:** Python 3.x

```bash
# Clone o repositório
git clone https://github.com/gab-angel-dev/embeddings_py.git
cd embeddings_py

# Execute o pipeline de busca por similaridade
python3 main.py
```

**Exemplo de uso interativo:**

```
Digite um texto: o rato roeu a roupa do rei de roma
Deseja continuar? s/n  s
Digite um texto: algebra linear aplicada em python
Deseja continuar? s/n  n
Agora um texto para comparar similaridade:
Digite um texto: o rato roeu minhas roupas

            O vetor mais similar foi: [4, 0, 0, 2, 3, 0, 0, 0, 1, 0, 0, 0, 1, 0, 6, 1, 0, 5, 0, 1, 2, 0, 0, 0, 0, 0]
            Texto correspondente: o rato roeu a roupa do rei de roma 
            Produto Escalar: 62
```

Para usar as operações vetoriais diretamente:

```python
from operacoes.operacoes_01 import produto_escalar, produto_vetorial

v1 = [1, 2, 3]
v2 = [4, 5, 6]

print(produto_escalar(v1, v2))   # 32.0
print(produto_vetorial(v1, v2))  # [-3, 6, -3]
```

---

## 💡 Como Funciona o Mini-Sistema de Embeddings

Este projeto é uma versão ultra-simplificada do que sistemas como Word2Vec ou os embeddings do OpenAI fazem:

```
Texto → Representação Numérica (vetor) → Comparação por Similaridade → Resultado
```

A ideia central é que textos com palavras parecidas terão distribuições de letras parecidas, gerando vetores próximos no espaço matemático. A similaridade é medida pelo **produto escalar**: quanto maior o valor, mais similares os vetores.

> ⚠️ Em produção, embeddings reais usam redes neurais e centenas ou milhares de dimensões. Aqui o objetivo é entender o **conceito**, não replicar a performance.

---

## 📚 Conceitos Abordados

- Álgebra Linear aplicada (vetores, produtos, módulo)
- Representação vetorial de dados textuais
- Busca por similaridade com produto escalar
- Organização modular de código Python
- Boas práticas com `if __name__ == '__main__'`

---

## 🔮 Próximos Passos

- [ ] Implementar cosseno de similaridade (mais robusto que produto escalar puro)
- [ ] Adicionar normalização TF-IDF para embeddings mais expressivos
- [ ] Cobrir operações com testes unitários (`pytest`)
- [ ] Implementar `angulo_vetores()` em `operacoes_02.py`
---

## 🤝 Contribuições

Projeto de estudos pessoal, mas sugestões e PRs são bem-vindos!

---

*Feito com curiosidade e muita álgebra linear* 📐