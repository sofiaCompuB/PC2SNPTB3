# EJ2 SNPT
#Clase alumno con nombre y promedio 

#Poner una letra con color

import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Sofia")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Mostrar texto rojo
print(Fore.RED + "Texto en color rojo😾" + Style.RESET_ALL)

print("sofia patzan😜")


#hacemos la clase estudiante 
class Estudiante():
    def __init__(self, nombre, nota):
        #definimos las variables de nombre y nota
        self.nombre = nombre 
        self.nota = nota

    def imprimir(self):
        print(f"Nombre🐱: {self.nombre}\nNota🧐: {self.nota}")
 # hacemos el resultado de que si es mayor o igual a 60 aparece aprobado
    def resultados(self):
        if self.nota >= 60:
            print("¡Has APROBADO!✅")
        else: # si es contrario, reprobado
            print("¡Has REPROBADO!❎")

# Crear primer objeto Estudiante 
estudiante1 = Estudiante(nombre="Sofia🐸", nota=60)
estudiante1.imprimir() # mandamos a imprimir 
estudiante1.resultados()       