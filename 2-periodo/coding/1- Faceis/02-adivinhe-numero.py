import random

segredo = random.randint(1, 100)
limite = 7
tentativas = 0

while tentativas < limite:
    palpite = int(input("Seu palpite: "))

    if palpite == segredo:
        print(f"Parabéns! Você acertou em {tentativas} tentativa(s)!")
        break
    elif palpite > segredo:
        print("Menor!")
        tentativas += 1
    else:
        print("Maior!")
        tentativas += 1
else:
    print(f"Acabaram as tentativas! O número sorteado era: {segredo}")
