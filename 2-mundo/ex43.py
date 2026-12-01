"""

43: Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu Índice de Massa Corporal (IMC) e mostre seu status, de acordo com a tabela abaixo:

- IMC abaixo de 18,5: Abaixo do Peso

- Entre 18,5 e 25: Peso Ideal

- 25 até 30: Sobrepeso

- 30 até 40: Obesidade

- Acima de 40: Obesidade Mórbida

"""

def menu():
    print("-" * 50)
    print("\t Calculadora de IMC")
    print("-" * 50)

def calculo_imc(w, h):
    imc = w / (h ** 2)
    match imc:
        case _ if imc < 18.5:
            print("Abaixo do Peso")
            print(f"Seu IMC = {imc:.2f}")
        case _ if imc >= 18.5 and imc < 25:
            print("Peso Ideal") 
            print(f"Seu IMC = {imc:.2f}")
        case _ if imc >= 25 and imc < 30:
            print("Sobrepeso")
            print(f"Seu IMC = {imc:.2f}")
        case _ if imc >= 30 and imc < 40:
            print("Obesidade")
            print(f"Seu IMC = {imc:.2f}")
        case _ if imc >= 40:
            print("Obesidade Mórbida")
            print(f"Seu IMC = {imc:.2f}")

def main():

    menu()

    w = float(input("Digite o seu peso em KG: ")) # Weigh = Peso
    while w < 0:
        print("O peso não pode ser negativo.")
        w = float(input("Digite o seu peso em KG: "))
    h = float(input("Digite sua altura em M: ")) # Height = Altura
    while h < 0:
        print("A altura não pode ser negativa.")
        h = float(input("Digite sua altura em M: "))
    calculo_imc(w, h)

main()