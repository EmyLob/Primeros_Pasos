# *************** codigo principal de python ***********************
""""
while True:
    print("Digite la letra 'A' para Actualizar Sistema")
    print("Digite la letra 'E' para Eliminar Catálogo")
    print("Digite la letra 'C' para Crear Productos")
    print("Digite la letra 'S' para salir del programa")

    letra = str(input())

    if letra == 'S' or letra == 's':
        print("Finalizó con éxito\n")
        break
    else:
        print("Sigue dentro del proceso del DO WHILE\n")

print("EL DO-WHILE ha finalizado\n")
"""

def capturar():
    letra = str(input())
    return letra

def procesar():

    while True:
        print("Digite la letra 'A' para Actualizar Sistema")
        print("Digite la letra 'E' para Eliminar Catálogo")
        print("Digite la letra 'C' para Crear Productos")
        print("Digite la letra 'S' para salir del programa")

        letra = capturar()

        if letra == 'S' or letra == 's':
            print("Finalizó con éxito\n")
            break
        else:
            print("Sigue dentro del proceso del DO WHILE\n")
    mensaje=mensajeria()


def mensajeria():
    print("EL DO-WHILE ha finalizado\n")


resultado=procesar()