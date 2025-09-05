import os
os.system("cls")

num1 = float(input("Digite o primeiro valor para calcular: "))
num2 = float(input("Digite o segundo valor para calcular: "))

operacao = str(input("Digite qual operação você deseja: '+' '-' '*' '/'. "))

match operacao:
    case "+":
        print(f"O resultado é: {num1+num2}. ")
    case "-":
        print(f"O resultado é: {num1-num2}. ")
    case "*":
        print(f"O resultado é: {num1*num2}. ")
    case "/":
        print(f"O resultado é: {num1/num2}. ")
    case _:
        print("Use apenas as operacionais mencionadas.")