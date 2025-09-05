import os
os.system("cls")
# ENTRADA DE DADOS.
nome = str(input("Qual seu nome?: "))
sexo = str(input("Qual seu sexo? M/F: ")).upper()
ec = str(input("Qual seu estado civil? CASADO (A)/SOLTEIRO (A): ")).upper()
# VERIFICAÇÃO DE COMPATIBILIDADE.
if sexo == "F" and ec == "CASADA":
    tempo_de_casada = str(input("Quanto tempo de casada?: "))
# SAÍDA DE DADOS.
print(f"Seu nome: {nome}")
print(f"Seu sexo: {sexo}")
print(f"Seu estado cívil: {ec}")

if sexo == "F" and ec == "CASADA":
    print(f"Tempo de casada: {tempo_de_casada}. ")