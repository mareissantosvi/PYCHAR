s = 0
for i in range(0, 6):
    num = int(input("Digite um número: \n"))
    if num % 2 == 0:
        s += num
print("Somas: {}.".format(s))

# esse codigo soma todos os números pares fornecidos pelo usuário, e imprime a soma.