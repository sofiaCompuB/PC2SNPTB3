# EJ1 SNPT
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


# Definimos la clase Alumno, que sirve como una plantilla para crear alumnos
class Alumno:

    # Este es el constructor. Se ejecuta solo cuando creamos un alumno
    def __init__(self, nombre, promedio):
        # Guardamos el nombre que nos dan dentro del alumno
        self.nombre = nombre
        # Guardamos el promedio que nos dan dentro del alumno
        self.promedio = promedio

    # Funcion para que el alumno nos diga su nombre
    def obtener_nombre(self):
        return self.nombre

    # Funcion para que el alumno nos diga su promedio
    def obtener_promedio(self):
        return self.promedio

    # Funcion para cambiar el promedio viejo por uno nuevo
    def cambiar_promedio(self, nuevo_promedio):
        self.promedio = nuevo_promedio


# Pedimos al usuario que escriba los datos desde su teclado
nombre_ingresado = input("Ingrese el nombre del alumno: ")
promedio_ingresado = float(input("Ingresa el promedio del alumno: "))

# Creamos el objeto 'alumno1' usando los datos que escribio el usuario
alumno1 = Alumno(nombre_ingresado, promedio_ingresado)

# Mostramos en pantalla los datos que guardamos en el alumno
print("Nombre del alumno:", alumno1.obtener_nombre())
print("Promedio del alumno:", alumno1.obtener_promedio())

# Pedimos un numero nuevo para cambiar el promedio
nuevo_promedio = float(input("Ingrese un nuevo promedio para el alumno: "))

# Usamos la funcion para actualizar el promedio del alumno
alumno1.cambiar_promedio(nuevo_promedio)

# Mostramos el promedio ya cambiado para comprobar que funciono
print("Nuevo promedio actualizado:", alumno1.obtener_promedio())