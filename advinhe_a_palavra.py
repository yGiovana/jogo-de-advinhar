import random
from palavras import palavras
palavra = random.choice(palavras)

letras = []
chances = 5
ganhou = False

while True:
    for letra in palavra:
        if letra.lower() in letras:
            print(letra, end=" ")
        else:
            print("-", end=" ")
    print(f"Você ainda tem {chances} chances.")

    tentativa=input("Escolha uma letra: ")

    letras.append(tentativa.lower())

    if tentativa.lower() not in palavra.lower():
        chances -= 1

    ganhou = True
    for letra in palavra:
        if letra.lower() not in letras:
            ganhou = False


    if chances == 0 or ganhou:
       break

if ganhou:
    print(f"Ebaa, você acertou! A palavra é {palavra}")
else:
    print(f"Que pena, você errou :( . A palavra é {palavra}")
