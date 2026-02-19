import math
#lectura de datos
def leerDatos():
    n=int(input("dame un valor de n :"))
    return n
#proceso de datos
def calcularN(n):
    aprox=math.sqrt(2*math.pi)*(math.e**(-n))*(n**(n+1/2))
    return aprox
#mostrar resultado
def mostrarResultado(aprox):
    print ("Aproximación de n!:", aprox)
    
#bloque de codigo principal
#llamada a las funciones
def ejercicio2():
    n= leerDatos()
    aprox= calcularN(n)
    mostrarResultado(aprox)