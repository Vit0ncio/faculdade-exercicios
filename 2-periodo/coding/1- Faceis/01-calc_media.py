def ler_notas(numero):
    total_notas = 0
    for i in range(numero):
        while True:
            nota = float(input(f"Nota {i + 1}: "))

            if nota > 10 or nota < 0:
                print(f"Nota {i + 1} inválida!")
            else:
                break

        total_notas += nota
    return total_notas

def ler_frequencia():
    while True:
        frequencia = float(input("Digite a frequência (em %): "))

        if frequencia > 100 or frequencia < 0:
            print("Frequência inválida!")
        else:
            break

    return frequencia

def situacao(total_notas, qtd_notas, frequencia):
    media = total_notas / qtd_notas

    if media >= 7 and frequencia >= 75:
        return "Aprovado"
    elif media >= 4 and frequencia >= 75:
        return "Recuperação"
    else:
        return "Reprovado"

qtd_notas = int(input("Digite a quantidade de notas: "))

notas = ler_notas(qtd_notas)
frequencia = ler_frequencia()
resultado = situacao(notas, qtd_notas, frequencia)

print(resultado)
