import os
os. system ("cls")


renda = float(input("Digite sua renda mensal: R$ "))
emprestimo = float(input("Digite o valor total do empréstimo solicitado: R$ "))
prestacoes = int(input("Digite o número de prestações desejado: "))


limite_emprestimo = renda * 10
valor_prestacao = emprestimo / prestacoes
limite_prestacao = renda * 0.3


if emprestimo <= limite_emprestimo and valor_prestacao <= limite_prestacao:
    print("Empréstimo aprovado!")
    print(f"Valor da prestação: R$ {valor_prestacao:.2f}")
else:
    print("Empréstimo negado.")
    if emprestimo > limite_emprestimo:
        print("Motivo: valor total do empréstimo excede 10x a renda mensal.")
    if valor_prestacao > limite_prestacao:
        print("Motivo: valor da prestação excede 30% da renda mensal.")
