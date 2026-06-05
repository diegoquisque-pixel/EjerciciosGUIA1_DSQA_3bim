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

lista = []
numero = int(input("Introduce un número en la lista:"))
while numero >= 0:
    lista.append(numero)
    numero = int(input("Introduce un número en la lista:"))

for numero in lista:
    print(numero, " ", end="")