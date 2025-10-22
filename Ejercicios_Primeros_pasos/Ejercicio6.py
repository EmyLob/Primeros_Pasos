"""# Realizar un programa que por medio del número del mes
# indique el nombre del mes que le corresponde al número

# *************** Código Principal de Python ********************
print("Digite un número del 1 al 12")
num = int(input())

match num:
    case 1:
        print("Enero")
    case 2:
        print("Febrero")
    case 3:
        print("Marzo")
    case 4:
        print("Abril")"""

def capturar():
    print("Digite un número del 1 al 12")
    num = int(input())
    return num

def procesar():
    num=capturar()
    match num:
        case 1:
            mensaje="Enero"
        case 2:
            mensaje="Febrero"
        case 3:
            mensaje="Marzo"
        case 4:
            mensaje="Abril"
    return mensaje

def mostar():
    mensaje=procesar()
    print(mensaje)

imprimir=mostar()



