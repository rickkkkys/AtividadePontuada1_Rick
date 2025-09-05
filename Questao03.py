import os
os.system("cls")
# ENTRADA DE DADOS.
valorA = int(input("Insira o valor 'A': "))
valorB = int(input("Insira o valor 'B': "))
# VERIFICAÇÃO DE COMPATIBILIDADE + CALCULOS
if valorA == valorB:
    valorC = (valorA + valorB) 
    operacao = "Soma"
else:
    valorC = (valorA * valorB)
    operacao = "Multiplicação"
# SAÍDA DE DADOS.
print(f"O valor 'A' é de: '{valorA}' ")
print(f"O valor 'B' é de: '{valorB}' ")
print(f"O novo valor atribuido: 'C' é de: '{valorC}.' Pois foi a {operacao} de 'A + B'.  ")