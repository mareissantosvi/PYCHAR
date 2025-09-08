print("**************************************")
print("Bem-vindo ao jogo de adivinhação!")
print("**************************************")

numero_secreto = 40
total_de_tentativas = 3
rodada = 1

while rodada <= total_de_tentativas:
    print(f"Tentativa {rodada} de {total_de_tentativas}")
    chute = int(input("Digite o seu número: "))
    print("voce digitou: ",chute)

    if numero_secreto == chute:
        print("Você acertou!")
    elif chute > numero_secreto:
        print("Você errou! Seu chute foi maior que o número secreto.")
    else:
        print("Você errou! Seu chute foi menor que o número secreto.")

    print("")
    rodada = rodada+1
print("Fim de jogo")