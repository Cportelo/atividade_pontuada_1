import os
os. system


kg_morango = float(input("Digite a quantidade de morangos (Kg): "))
kg_maca = float(input("Digite a quantidade de maçãs (Kg): "))


if kg_morango <= 5:
    preco_morango = 2.50
else:
    preco_morango = 2.20


if kg_maca <= 5:
    preco_maca = 1.80
else:
    preco_maca = 1.50


total_morango = kg_morango * preco_morango
total_maca = kg_maca * preco_maca


total_kg = kg_morango + kg_maca
total_compra = total_morango + total_maca


if total_kg >= 10 or total_compra > 15:
    desconto = total_compra * 0.10
else:
    desconto = 0


valor_final = total_compra - desconto


print(f"Valor total da compra: R$ {total_compra:.2f}")
if desconto > 0:
    print(f"Desconto aplicado: R$ {desconto:.2f}")
print(f"Valor a pagar: R$ {valor_final:.2f}")
