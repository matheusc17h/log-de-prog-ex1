exercício 8 :

tesouro = 3
tentativas = 5

for i in range(tentativas):
    chute = int(input("Escolha um número de 1 a 5: "))

    if chute == tesouro:
        print("💎 Você encontrou o tesouro!")
        break
    else:
        print("❌ Nada aqui...")

else:
    print("😢 Acabaram as tentativas!")
    print("O tesouro estava no número", tesouro)
