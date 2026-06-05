import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.LIGHTGREEN_EX + "Texto en color ")
print("😹😹")

# DIEGO QUISQUE
# Ejercicios de Listas

import random

lista = []
for indice in range(1, 11):
    lista.append(random.randint(1, 10))

# Ordeno la lista
lista.sort()

# Recorro el vector ordenado
for numero in lista:
    print(numero, " ", end="")