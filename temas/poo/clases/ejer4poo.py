class Ejercicio4():
    def __init__(self):
        self.A=0
        self.B=0
        self.C=0
        self.d=0
        self.mensaje=()
    def leer_Datos(self):
          A = int(input("Introduce el valor de A: "))
          B = int(input("Introduce el valor de B: "))
          C = int(input("Introduce el valor de C: "))
    def analizar_datos(self):
        self.d = self.B**2-4*self.A*self.C
        if self.d > 0: 
            self.mensaje ="-----La gráfica es una hipérbola-----"
        if self.d == 0:
            if self.A == 0 and self.C == 0:
                self.mensaje= "-----La gráfica es una recta-----"
        else:
            self.mensaje= "-----la gráfica es una parábola-----"

        if self.d < 0:
            if self.A == self.C:
                self.mensaje= "-----La gráfica es una circunferencia-----"
        else:
            self.mensaje= "-----la gráfica es una elipse-----"
        return self.mensaje
    def mostrar_mensaje(self):
            print(self.mensaje)
