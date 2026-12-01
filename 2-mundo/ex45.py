# 45 - Crie um programa que faça o computador jogar Jokenpô com você.

from random import randint
import time

print("Suas opções: ")
print("[1] - Pedra \n[2] - Papel \n[3] - Tesoura")
jogada_player = int(input("Sua jogada: "))
while jogada_player >= 4:
    print("Favor, selecionar uma opção válida!")
    jogada_player = int(input("Sua jogada: "))

jogada_bot = randint(1, 4)

print("JO")
time.sleep(1)
print("KEN")
time.sleep(1)
print("PO!")
time.sleep(1)

match jogada_player:
    case 1:
        escolha_player = "Pedra"
    case 2:
        escolha_player = "Papel"
    case 3:
        escolha_player = "Tesoura"

match jogada_bot:
    case 1:
        escolha_bot = "Pedra"
    case 2:
        escolha_bot = "Papel"
    case 3:
        escolha_bot = "Tesoura"
  
if jogada_player == jogada_bot:
    print("Empate!")
    print(f"Você escolheu: {escolha_player}")
    print(f"O computador escolheu: {escolha_bot}")
elif jogada_player < jogada_bot:
    print("Você Perdeu!")
    print(f"Você escolheu: {escolha_player}")
    print(f"O computador escolheu: {escolha_bot}")
else:
    print("Você Ganhou!")
    print(f"Você escolheu: {escolha_player}")
    print(f"O computador escolheu: {escolha_bot}")