idade_str =input("digite sua idade:")
idade =int(idade_str)

if(idade>18):
    print("voce e maior de idade.")
else:
    if(idade<12):
        print("voce e uma criança.")
    elif(idade>12):
        print("voce e um adolescente.")