import os
os. system ("cls")

nome =str(input("Digite o nome: "))
sexo =str(input("Digite o sexo (m/f: "))
estado_civil = str (input("Digite o estado civil: "))


tempo_casada = None

if sexo == "f" and estado_civil == "Casada":
    tempo_casada = int(input("Digite tempo de casada ( em anos ):"))

print("\n---- Dados do Usuário --- ")
print (f"nome:  {nome}")
print (f"sexo:   {sexo}")
print (f"Estado civil: {estado_civil}")

if tempo_casada  :
    print (f"Tempo de casada : {tempo_casada} anos ")
