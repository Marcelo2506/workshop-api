import time
import random


def dobra_numero(num):
    return num * 2


def ler_ultimo_numero():
    try:
        with open('numeros.txt', 'r') as file:
            lines = file.readlines()
            if lines:
                return int(lines[-1].strip())
            else:
                print('arquivo vazio.')
                return None
    except FileExistsError:
        print("Arquivo nao encontrado")
        return None


if __name__ == "__main__":
    while True:
        num = ler_ultimo_numero()
        if num is not None:
            resultado = dobra_numero(num)
            print(f"O Dobro do ultimo numero {num} é {resultado}")
            time.sleep(1)
