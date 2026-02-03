
import random

numero_secreto = random.randint(1,10)

print("🎯 Tente adivinhar o número de 1 a 10")

chute = int(input("Digite seu chute: "))

if chute == numero_secreto:
    print("🎉 Você acertou!")
else:
    print(f"❌ Errou! O número era {numero_secreto}")