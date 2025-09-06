import os
os. system ("cls")

nome =str(input("Digite o nome: "))
sexo =str(input("Digite o sexo (M/F: "))
estado_civil = str (input("Digite o estado civil: ")).lower()


tempo_casada = None

if  sexo.lower() == "f" and estado_civil == "Casada":
    tempo_casada = int(input("Digite tempo de casada ( em anos ):"))

print("\n---- Dados do Usuário --- ")
print (f"nome:  {nome}")
print (f"sexo:   {sexo}")
print (f"Estado civil: {estado_civil}")

if tempo_casada  :
    print (f"Tempo de casada : {tempo_casada} anos ")
