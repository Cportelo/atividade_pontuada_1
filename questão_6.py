import os
os. system ("cls")
nota_1 = float(input("digite primeira nota: "))
nota_2 = float(input("digite segunda nota: "))

media = (nota_1 + nota_2) / 2 

print(f"a média é : {media:.2f}")

if media >=6:
    print("parabens, você foi aprovado ! ")

elif 4.1 <= media <= 5.9:
    print("você está de recuperação! ")

else:
    print("você foi reprovado. Estude mais na proxima vez !")
