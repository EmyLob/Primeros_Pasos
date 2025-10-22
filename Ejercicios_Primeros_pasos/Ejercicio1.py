#capturar, procesar(bucle),imprimir

# ************ codigo principal de python ************

"""
print("Digite un numero: ")
numero = int(input())

if numero > 0:
    print("El numero es positivo.")
elif numero == 0:
    print("El numero es neutro.")
else:
    print("El numero es negativo.")
"""


def capturar():
    numero = int(input("Digite un numero: "))
    return numero 

def procesar(numero):
    if numero > 0:
        mensaje="El numero es positivo."
    elif numero == 0:
        mensaje="El numero es neutro."
    else:
        mensaje="El numero es negativo."
    return mensaje

def imprimir (mensaje):
    print(mensaje)


numero=capturar()
mensaje=procesar(numero)
mostara=imprimir(mensaje)


