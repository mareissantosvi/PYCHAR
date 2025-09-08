num=int(input("Digite um numero a ser convertido:\n"))
base=int(input('''escolha a base da conversao:
para binario digite 1
para octal digite 2
para hexadecimal digite 3
sua escolha:\n'''))
if base==1:
    print("conversao para binario")
    print("{} convertido para binario e: {}. " .format(num, bin(num)[2:]))
elif base==2:
    print("conversao para octal")
    print("{} convertido para octal e: {}. ".format(num, oct(num)[2:]))
elif  base==3:
    print("conversao para hexadecimal")
    print("{} convertido para hexadecimal e: {}. ".format(num, hex(num)[2:]))
else:
    print("Por favor escolha apenas 1,2 ou 3.")