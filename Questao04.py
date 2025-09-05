import os
os.system("cls")

qnt_morango = int(input("Quantidade de morangos em Quilogramas desejada: "))
qnt_maca = int(input("Quantida de maçãs em Quilogramas desejada: "))

if qnt_morango >= 5:
    preco_morango = qnt_morango * 2.20
else:
    preco_morango = qnt_morango * 2.50

if qnt_maca >= 5:
    preco_maca = qnt_maca * 1.50
else:
    preco_maca = qnt_maca * 1.80

total_kg = qnt_morango + qnt_maca
total_preco = preco_morango + preco_maca

if total_kg >= 10 or total_preco >= 15:
    desconto = total_preco * 0.10
else:
    desconto = 0

valorfinal = total_preco - desconto

print(f"Valor final a pagar é de {valorfinal}.")


