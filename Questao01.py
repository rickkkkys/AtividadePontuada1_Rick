import os
os.system("cls")
# ENTRADA DE DADOS.
valorA = float(input("Insira o Valor A: "))
valorB = float(input("Insira o Valor B: "))
valorC = float(input("Insira o Valor C: "))

print("Agora iremos calcular 'A + B' e descobrir se é maior ou menor que 'C'")
# PROCESSAMENTO DOS DADOS.
soma = (valorA+valorB)
# SAIDA DE DADOS.
print(f"O valor de C é: {valorC}" )
print(f"O valor da soma é: {soma}" )

if soma > valorC:
    print("O valor de 'A + B' é maior que o valor de 'C'. ")
elif soma < valorC:
    print("O valor de 'A + B' é menor que o valor de 'C'. ")
else:
    print("O valor da soma de 'A + B' é igual ao valor de 'C'. ")

print()

print("FIM!")
