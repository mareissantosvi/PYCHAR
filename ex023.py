s = 0
for num in range(1, 501):  # de 1 até 500
    if num % 2 != 0:  # Ímpares
        if num % 3 == 0:  # Ímpares múltiplos de 3
            s += num  # soma = soma + num
print("A soma dos múltiplos é: {}.".format(s))

 #O esse codigo  soma todos os números ímpares múltiplos de 3 entre 1 e 500, e imprime essa soma.