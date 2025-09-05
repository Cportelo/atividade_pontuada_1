import os
os. system ("cls")

n_1: float(input("digite um numéro: "))
n_2: float(input("digite um numéro: "))

operacao = str(input("digite a operação desejada +, -, *, / : "))

soma = (n_1 + n_2)
subtracao = (n_1 - n_2)
divisao = (n_1 / n_2)
mutplicacao = (n_1 * n_2)

match operacao: 
    case "+"
        print (f"o resultado da soma :")