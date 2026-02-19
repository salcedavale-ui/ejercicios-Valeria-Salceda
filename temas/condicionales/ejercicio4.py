def leer_datos():
#entrada de datos
  A = int(input("Introduce el valor de A: "))
  B = int(input("Introduce el valor de B: "))
  C = int(input("Introduce el valor de C: "))
  return A,B,C

def analizar_datos(A,B,C):
  d = B**2-4*A*C
  if d > 0: 
    mensaje ="-----La gráfica es una hipérbola-----"
    
  if d == 0:
    if A == 0 and C == 0:
      mensaje= "-----La gráfica es una recta-----"
    else:
      mensaje= "-----la gráfica es una parábola-----"

  if d < 0:
    if A == C:
      mensaje= "-----La gráfica es una circunferencia-----"
    else:
      mensaje= "-----la gráfica es una elipse-----"
  return mensaje

def mostrar_mensaje(mensaje):
  print(mensaje)
    
def ejercicio_4():
  A,B,C = leer_datos()
  mensaje = analizar_datos(A,B,C)
  mostrar_mensaje(mensaje)