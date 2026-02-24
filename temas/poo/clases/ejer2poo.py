import math
class Ejercicio2():

    def __init__(self):
        self.n=0
        self.aprox=0
    def leerDatos(self):
        self.n=int(input("dame un valor de n: "))
    def CalcularN(self):
        self.aprox=math.sqrt(2*math.pi)*(math.e**(-n))*(n**(n+1/2))
    def mostrarResultado(self):
        print ("Aproxmación de n!: ", self.aprox)

