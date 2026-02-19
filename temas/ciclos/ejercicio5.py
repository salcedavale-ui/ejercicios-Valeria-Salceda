import math
def leerDatos():
  x = float(input("x: "))
  tol = float(input("Tolerancia: "))
  return x, tol

def calcularAprox(x, tol):
  k = 0
  aprox = 0
  valorReal = math.atan(x)
  error = tol + 1

  while error > tol:
    aprox += (-1)**k * (x**(2*k+1)) / (2*k+1)
    #aprox = aprox + (-1)**k * (x**(2*k+1)) / (2*k+1)
    error = math.fabs((valorReal-aprox)/valorReal)*100
    k += 1
  return aprox, error, valorReal, k

def mostrarResultados(aprox, error, valorReal, k):
  print("aprox= ", aprox)
  print("error= ", error)
  print("valor real= ", valorReal)
  print("k= ", k)
  
def ejercicio_5():  
    #LLamadas a las funciones
    x, tol = leerDatos()
    aprox, error, valorReal, k = calcularAprox(x, tol)
    mostrarResultados(aprox, error, valorReal, k)

