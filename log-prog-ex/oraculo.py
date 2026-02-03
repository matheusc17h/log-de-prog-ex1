print("ORÁCULO ")

tema = input("Pergunte sobre (funções, loops, variáveis, listas): ").lower()

if tema == "funções":
    print("Funções são blocos de código reutilizáveis. Use: def nome():")
    
elif tema == "loops":
    print("Loops repetem ações. Use for ou while.")
    
elif tema == "variáveis":
    print("Variáveis guardam valores. Ex: idade = 18")
    
elif tema == "listas":
    print("Listas guardam vários valores. Ex: frutas = ['maçã','banana']")
    
else:
    print("🤔 Ainda estou aprendendo sobre isso...")