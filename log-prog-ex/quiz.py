print("QUIZ RÁPIDO")

quiz = [
    ["Quanto é 7+7?", "14"],
    ["Qual animal late?", "cachorro"],
    ["Qual é o Esporte mais Amado no Brasil?", "Futebol"]
]

pontos = 0

for item in quiz:
    r = input(item[0] + " ")
    
    if r.lower() == item[1]:
        print("Acertou")
        pontos += 1
    else:
        print("Errou")

print("Você fez", pontos, "pontos")
