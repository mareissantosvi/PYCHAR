s =str(input("digite M ou F:\n")).strip().upper()[0]
while s not in "MmFf":
      s=str(input("caro asno,digite M ou F:\n")).strip().upper()[0]
print("sexo do(a) fela é: {}".format(s))