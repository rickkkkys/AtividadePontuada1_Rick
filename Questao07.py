import os
os.system("cls")

desc_produto = str(input("Digite o nome do produto: "))
qnt_produto = int(input("Digite a quantidade escolhida do produto: "))
preco_uni = float(input("Digite o preço unítario do produto: "))

total = qnt_produto * preco_uni 

if qnt_produto <= 5:
    desconto = total * 0.02
elif qnt_produto > 5 or qnt_produto <= 10:
    desconto = total * 0.03
elif qnt_produto > 10:
    desconto = total * 0.1
else:
    desconto = 0 

valorfinal = total - desconto

print(f"O nome do produto desejado é: {desc_produto}. ")
print(f"A quantidade desejada do produto é: {qnt_produto}. ")
print(f"O valor unítario do produto é de: {preco_uni}. ")
print(f"O valor total a se pagar, com descontos, será de: {valorfinal}. ")
