import os

# --- Função para limpar a tela que funciona em Windows, Mac e Linux ---
def limpar_tela():
    # 'nt' é para Windows, 'posix' é para Mac/Linux
    os.system('cls' if os.name == 'nt' else 'clear')

# Chamada da função para limpar a tela
limpar_tela()

# --- Definição dos preços base por litro ---
preco_gasolina = 6.59
preco_alcool = 3.79

# --- Bloco de execução com tratamento de erro ---
try:
    # --- Entrada de Dados ---
    litros_vendidos = float(input("Digite o número de litros vendidos: "))
    tipo_combustivel = input("Digite o tipo de combustível (A para Álcool, G para Gasolina): ").strip().upper()

    # --- Lógica de Cálculo e Decisão ---
    if tipo_combustivel == 'A':
        if litros_vendidos <= 25:
            desconto = preco_alcool * 0.10  # Desconto de 10%
        else:
            desconto = preco_alcool * 0.20  # Desconto de 20%
        
        valor_a_pagar = (preco_alcool - desconto) * litros_vendidos
        
        # SAÍDA: Usando o método .format() que é compatível com todas as versões de Python 3
        print("\nO valor total a ser pago é: R$ {:.2f}".format(valor_a_pagar))

    elif tipo_combustivel == 'G':
        if litros_vendidos <= 25:
            desconto = preco_gasolina * 0.15  # Desconto de 15%
        else:
            desconto = preco_gasolina * 0.30  # Desconto de 30%
        
        valor_a_pagar = (preco_gasolina - desconto) * litros_vendidos
        
        # SAÍDA: Usando o método .format()
        print("\nO valor total a ser pago é: R$ {:.2f}".format(valor_a_pagar))
    
    else:
        print("\nErro: Tipo de combustível inválido. Por favor, digite 'A' ou 'G'.")

except ValueError:
    print("\nErro: A quantidade de litros deve ser um número válido.")

# Mensagem final, exibida sempre ao terminar a execução
print("FIM!!")