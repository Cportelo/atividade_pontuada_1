import os
os. system ("cls")

produto = input("Digite a descrição do produto: ")
quantidade = int(input("Digite a quantidade adquirida: "))
preco_unitario = float(input("Digite o preço unitário (R$): "))


total = quantidade * preco_unitario

# Determinação do desconto
if quantidade <= 5:
    desconto_percentual = 2
elif quantidade <= 10:
    desconto_percentual = 3
else:
    desconto_percentual = 5

desconto = (desconto_percentual / 100) * total
total_a_pagar = total - desconto


print("\n----- RESUMO DA COMPRA -----")
print(f"Produto: {produto}")
print(f"Quantidade: {quantidade}")
print(f"Preço unitário: R$ {preco_unitario:.2f}")
print(f"Total bruto: R$ {total:.2f}")
print(f"Desconto ({desconto_percentual}%): R$ {desconto:.2f}")
print(f"Total a pagar: R$ {total_a_pagar:.2f}")
