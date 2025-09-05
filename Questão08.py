import os
os.system("cls")

print("As cores disponiveis são: Verde, Azul, Amarelo e Vermelho.")
corCD = str(input("Qual a cor do CD desejada?")).upper ()

match corCD:
    case "VERDE":
        print("O valor do CD Verde é de: R$10,00")
    case "AZUL":
        print("O valor do CD Azul é de: R$20,00")
    case "AMARELO":
        print("O valor do CD Amarelo é de: R$30,00")
    case "VERMELHO":
        print("O valor do CD Vermelho é de: R$40,00")
    case _:
        print("Por favor, escolher uma das cores citadas a cima.")

print("FIM!!")