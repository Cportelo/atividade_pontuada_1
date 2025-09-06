import os
os. system ("cls")

A = int(input("digite um numéro: "))
B = int(input("digite um numéro: "))

operacao = str(input("digite a operação desejada +, -, *, / : "))

soma = (A+B)
subtracao = (A-B)
divisao = (A/B)
mutiplicacao = (A*B)

match operacao: 
    case "+":
        print (f"o resultado da soma: {soma}")
    case "-": 
        print (f"o resultado da subtração: {subtracao} ")
    case "*":
        print(f"o resultado e mutiplicação:  {mutiplicacao}")
    case "/":
        print(f"o resultado da divisão : {divisao}")
    case "_":
        print("opereção invalida")