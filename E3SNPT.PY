# EJ3 SNPT
#Crea una clase “Persona” Con atributos nombre y edad. 

#Poner una letra con color

import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Sofia")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Mostrar texto rojo
print(Fore.RED + "Texto en color rojo😾" + Style.RESET_ALL)

print("sofia patzan😜")

#definimos la clase persona 
class Persona:
    # Metodo para iniciar los objetos 
    def __init__(self, n, e):
        # Atributos 
        self.nombre = n 
        self.edad = e    # Asigna la edad recibida

    # metodo que define las funciones de la clase
    def cumpleaños(self):
        self.edad += 1 #Incrementa 


# Solicita los datos al usuario 
p = Persona(input("Ingrese nombre: "), int(input("Ingrese edad: ")))

# Llama dos veces al metodo cumpleaños para sumar 2 años
p.cumpleaños()
p.cumpleaños()

#Se hace el print que muestre el resultado 
print(f"{p.nombre} cumple {p.edad} años")

