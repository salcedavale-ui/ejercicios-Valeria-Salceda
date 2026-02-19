import math

#Lectura de datos
def leerDatos() :
  a = int(input("dame un valor de a: "))
  b = int(input("dame un valor de b: "))
  c = int(input("dame un valor de c: "))
  return a,b,c

#proceso de datos
def calcularX(a,b,c):
  x = math.sqrt((b-a**2)) / (c)
  return x

#mostrar resultados
def mostrarResultado(x):
  print("x= ",x)

#bloque de codigo principal
#llamada a las funciones
def ejercicio1():
  a, b, c = leerDatos()
  x = calcularX(a,b,c)
  mostrarResultado(x)

