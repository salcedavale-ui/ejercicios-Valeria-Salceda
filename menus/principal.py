from temas.basicos.ejercicio1 import ejercicio1
from temas.basicos.ejercicio2 import ejercicio2
from temas.listas.ejercicio3 import ejercicio_3
from temas.condicionales.ejercicio4 import ejercicio_4
from temas.ciclos.ejercicio5 import ejercicio_5
from temas.poo.clases.ejer1poo import Ejercicio1
from temas.poo.clases.ejer2poo import Ejercicio2
from temas.poo.clases.ejer3poo import Ejercicio3
from temas.poo.clases.ejer4poo import Ejercicio4
from temas.poo.clases.ejer5poo import Ejercicio5
#carpeta.carpeta.archivo                               funcion

def menuPrincipal():
    while True: 
        print(" \n\n :: Menú principal :: ")
        print("1.- Ejercicio 1")
        print("2.- Ejercicio 2")
        print("3.- Ejercicio 3")
        print("4.- Ejercicio 4")
        print("5.- Ejercicio 5")
        print("6.- Salir")
        
        op = int(input("Elija la opción deseada: "))
        print ()
        match(op): #para decir las opcione que tenemos
            case 1:
                #ejercicio1()
                #crear el objeto de la clase
                e1 = Ejercicio1()
                #llamar al metodo a traves del objeto
                e1.leerDatos()
                e1.calcularX()
                e1.mostrarResulatos()
                print()
            case 2:
                ejercicio2()
                e2=Ejercicio2()
                e2.leerDatos()
                e2.calcularN()
                e2.mostrarResultado()
                print()
            case 3:
                ejercicio_3()
                e3=Ejercicio3()
                e3.leerDatos()
                e3.mostrar_datos()
                print()
            case 4:
                ejercicio_4()
                e4=Ejercicio4()
                e4.leer_Datos()
                e4.analizar_datos()
                e4.mostrar_mensaje()
                print()
            case 5:
                ejercicio_5()
                e5=Ejercicio5()
                e5.leerDatos()
                e5.calcularAprox()
                e5.mostrarResultados()
                print()
            case 6:
                print("hasta pronto")
                break 
            case _:
                print("opcion no valida")