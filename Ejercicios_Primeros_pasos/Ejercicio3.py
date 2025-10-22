# realizar un programa que la variable sea diferente a cero
# este pidiendo un valor por consola e indicar si el número
# digitado es par o impar

# ******************** código principal de python ********************
"""
num = 1
while num != 0:
    print("Digite un número: ")
    num = int(input())

    if num % 2 == 0:
        print("El número es par")
    else:
        print("El número es impar")

print("Finalizó el programa")
"""

def capturar():
        num = int(input("Digite un número: "))
        return num

def procesar():
    num = 1
    while num != 0:
        num=capturar()
        mensaje=imprimir(num)
        print(mensaje)
    print("Finalizó el programa")  


def imprimir(num):
    if num % 2 == 0:
        mensaje="El número es par"
    else:
        mensaje="El número es impar"
    return mensaje


mostrar=procesar()

