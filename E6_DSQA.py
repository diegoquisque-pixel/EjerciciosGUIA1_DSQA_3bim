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

dias = [31,28,31,30,31,30,31,31,30,31,30,31]
nombre_mes = ["Enero","Febrero","Marzo","Abril","Mayo","Junio",
              "Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]

while True:
    mes = int(input("Introduce un mes (1-12):"))
    if mes < 1 or mes > 12:
        print("Error: mes incorrecto.")
    if mes>=1 and mes<=12: break

print("El mes de",nombre_mes[mes-1],"tiene",dias[mes-1],"dias.")