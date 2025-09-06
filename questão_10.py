import os
os.system("cls")  


preco_alcool = 3.79
preco_gasolina = 6.59


litros = float(input("Digite a quantidade de litros vendidos: "))
combustivel = input("Digite o tipo de combustível (A - Álcool, G - Gasolina): ").strip().upper()


desconto = 0
valor_bruto = 0


if combustivel == "A":
    valor_bruto = litros * preco_alcool
    if litros <= 25:
        desconto = 0.10
    else: 
        desconto = 0.20

elif combustivel == "G":
    valor_bruto = litros * preco_gasolina
    if litros <= 25:
        desconto = 0.15
    else:
        desconto = 0.30

else:
    print("Tipo de combustível inválido.")
    exit()  


valor_desconto = valor_bruto * desconto
valor_final = valor_bruto - valor_desconto

print(f"\nValor bruto: R$ {valor_bruto:.2f}")
print(f"Valor do desconto: R$ {valor_desconto:.2f}")
print(f"Valor a pagar: R$ {valor_final:.2f}")


                

 