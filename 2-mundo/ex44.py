"""
44: Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e condição de pagamento:

– à vista dinheiro/cheque: 10% de desconto

– à vista no cartão: 5% de desconto

– em até 2x no cartão: preço formal 

– 3x ou mais no cartão: 20% de juros

"""

def menu():
    print("=" * 50)
    print("\tMercadão da Esquina")
    print("=" * 50)


def calculo_pagamento(forma_de_pagamento: int, valor_produto: float) -> float:
    match forma_de_pagamento:
        case 1:
            valor_de_pagamento = valor_produto * 0.90
        case 2:
            valor_de_pagamento = valor_produto * 0.95
        case 3:
            valor_de_pagamento = valor_produto
            print(f"Duas parcelas de R$ {valor_de_pagamento / 2:.2f}")
        case 4:
            numero_parcelas = int(input("Número de parcelas: "))
            while numero_parcelas < 3:
                print("ERRO! Informe 3 parcelas ou mais.")
                numero_parcelas = int(input("Número de parcelas: "))
            valor_de_pagamento = valor_produto * 1.20
            print(f"{numero_parcelas} parcelas de R$ {valor_de_pagamento / numero_parcelas:.2f}")

    return valor_de_pagamento


def main():
    menu()
    valor_produto = float(input("Valor das Compras: "))
    while valor_produto < 0:
        print("ERRO!\nO valor dos produtos não pode ser negativo!")
        valor_produto = float(input("Valor das Compras: "))

    print("- Forma de pagamento -")
    print("[1] - À vista (dinheiro/cheque)")
    print("[2] - À vista no cartão")
    print("[3] - Em até 2x no cartão")
    print("[4] - Em 3x ou mais no cartão")
    forma_de_pagamento = int(input("Por favor, selecione a forma de pagamento: "))
    while forma_de_pagamento < 1 or forma_de_pagamento > 4:
        print("Por favor, revise a forma de pagamento!")
        forma_de_pagamento = int(input("Por favor, selecione a forma de pagamento: "))

    total = calculo_pagamento(forma_de_pagamento, valor_produto)
    print(f"Total a pagar: R$ {total:.2f}")


main()