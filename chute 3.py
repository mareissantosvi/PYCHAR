print("**************************************")
print("bem_vindo ao jogo de adivinhacao!")
print("**************************************")

numero_secreto =40

chute = int(input("digite um numero: "))
print("voce digitou: ", chute)

if(numero_secreto==chute):
    print("voce acertou!")
else:
    if(chute > numero_secreto):
        print("voce errou! seu chute foi maior que o numero secreto.")
    else:
        print("voce errou! o seu chute foi menor que o numero secreto.")

        print("fim de jogo")
