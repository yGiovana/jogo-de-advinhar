# 🔤 Jogo de Adivinhar a Palavra

Jogo de terminal em Python, no estilo forca: descubra a palavra secreta, letra por letra, antes que as chances acabem. As palavras são do mundo da programação.

## Como jogar

1. O jogo sorteia uma palavra e mostra um `-` para cada letra.
2. Digite uma letra por vez, maiúscula ou minúscula.
3. Cada erro gasta uma das 5 chances.
4. Você ganha ao completar a palavra.

```
- - - - i - i - - a i s Você ainda tem 3 chances.
Escolha uma letra: n
- - n - i - i - n a i s Você ainda tem 3 chances.
```

## Como rodar

É preciso ter o Python 3.6 ou superior. Não há dependências para instalar.

```bash
python advinhe_a_palavra.py
```

## Estrutura

| Arquivo | Conteúdo |
|---|---|
| `advinhe_a_palavra.py` | Lógica do jogo |
| `palavras.py` | Lista de palavras que podem ser sorteadas |

Para incluir palavras novas, adicione-as à lista em `palavras.py`.

## Conceitos aplicados

- Laços `while` e `for`, condicionais e listas
- Módulo `random` para o sorteio
- Separação do código em módulos
