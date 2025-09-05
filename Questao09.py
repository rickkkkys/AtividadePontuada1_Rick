import os
os.system("cls")

renda_mensal = float(input("Digite o valor da sua renda mensal: "))
valor_desejado = float(input("Digite o valor do emprestimo desejado: "))
mensalidade = int(input("De quantos meses você deseja dividir o pagamento?"))

valor_mensalidade = valor_desejado / mensalidade 

if renda_mensal < (valor_desejado / 10):
    print("Não está apto a fazer este empréstimo.")
elif valor_mensalidade >= (renda_mensal * 0.3):
    print("Você não esta apto para fazer este empréstimo.")
else:
    print("Você está apto para fazer esse empréstimo.")
print("FIM!!")