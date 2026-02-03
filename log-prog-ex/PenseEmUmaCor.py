import random

cores = ["vermelho","azul","verde","amarelo"]

cor = random.choice(cores)

while True:
    usuario = input("Adivinhe a cor: ").lower()

    if usuario == cor:
        print("🎉 Acertou!")
        break
    else:
        print("❌ Errou, tente de novo")
