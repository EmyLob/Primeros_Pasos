'''suma = 0  # se crea la variable global
print("Digite la cantidad de numeros para sumar: ")
cantidad = int(input())  # estar pendiente de los tipos de variables

for i in range(cantidad):
    print("Digite el Numero " + str(i + 1) + ": ")
    numero = int(input())
    suma = suma + numero

print("La sumatoria total es: " + str(suma))
'''


def capturar1():
   print("Digite la cantidad de numeros para sumar: ")
   cantidad = int(input())
   return  cantidad 

def capturar(i):
    print("Digite el Numero " + str(i + 1) + ": ")
    numero = int(input())
    return numero 

def proceso():
   suma = 0 
   cantidad= capturar1()
   for i in range(cantidad):
    numero=capturar(i)
    suma = suma + numero
   mensaje=imprimir(suma)

def imprimir(suma):
   print("La sumatoria total es: " + str(suma))



suma=proceso()
