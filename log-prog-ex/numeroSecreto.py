numero_secreto = 7

tentativas = 0

while True:
    chute = int(input("Digite um número: "))
    tentativas += 1

    if chute == numero_secreto:
        print("🎉 Parabéns! Você acertou!")
        print("Você acertou em", tentativas, "tentativas!")
        break
    else:
        print("❌ Errou, tente novamente!")

