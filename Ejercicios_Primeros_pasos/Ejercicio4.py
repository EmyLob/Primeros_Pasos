# *************** Codigo Central Main ********************
 # se crea la variable global
#print("Digite la cantidad de numeros para sumar: ")
#cantidad = int(input())  # estar pendiente de los tipos de variables

def capturar(i):
    print("Digite el Numero " + str(i + 1) + ": ")
    numero = int(input())
    return numero 

def proceso():
   suma = 0 
   for i in range(0, 10, 2):
    numero=capturar(i)
    suma = suma + numero
   mensaje=imprimir(suma)

def imprimir(suma):
   print("La sumatoria total es: " + str(suma))



suma=proceso()
