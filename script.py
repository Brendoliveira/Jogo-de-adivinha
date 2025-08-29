import random
import os

def tela():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def game():
    tela()
    print("Adivinhe o numero de 0 a 100")
    print("Tente a sua sorte")


    numero = random.randint(0,100)
    tentativas = 0
    acertou = False

    while not acertou:
        numeroJogado = int(input("Digite o numero de 0 a 100: "))
        tentativas += 1
        tela()

        if numeroJogado > numero:
            print("Alto de mais")
        elif numeroJogado < numero:
            print("Baixo de mais")
        else:
            acertou = True
            print(f'Tentativa: {tentativas}')
            print("Cagão")
            tela()

game()

