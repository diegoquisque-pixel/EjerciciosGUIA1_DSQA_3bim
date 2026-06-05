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

lista_numeros = []
# Primer recorrido para leer la lista
for indice in range(1, 11):
    lista_numeros.append(random.randint(1, 10))

## Segundo recorrido para mostrar el resultado
for numero in lista_numeros:
    print(numero, " ", numero ** 2, " ", numero ** 3)