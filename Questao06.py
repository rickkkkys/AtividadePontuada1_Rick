import os
os.system("cls")

nota1 = float(input("Digite sua primeira nota: "))
nota2 = float(input("Digite sua segunda nota: "))
print("")

media = (nota1 + nota2) / 2

print(f"Sua primeira nota foi: {nota1:.2f}")
print(f"Sua segunda nota foi: {nota2:.2f}")
print(f"Sua media foi: {media:.2f}")

if media >= 9:
    print(f"APROVADO!! PARABÉNS!! Sua media foi: {media}. ")
elif media < 9 and media >= 7.5:
    print(f"APROVADO!! PARABÉNS!! Sua media foi: {media}. ")
elif media < 7.5 and media >= 6:
    print(f"APROVADO!! PARABÉNS!! Sua media foi: {media}. ")
elif media < 6 and media >= 4.1:
    print(f"Você está de recuperação. sua media foi: {media}. ")
else:
    print(f"REPROVADO!! Estude mais na proxima. Sua media foi: {media}. ")