# EJ5 SNPT
#Fabrica que tenga los atributos de Llantas, Color y Precio;
#Poner una letra con color

import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Sofia")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Mostrar texto rojo
print(Fore.RED + "Texto en color rojo😾" + Style.RESET_ALL)

print("sofia patzan😜")

#Hacemos la clase fabrica 
class Fabrica():
    # Atributos de la clase principal 
    def __init__(self, llantas, color, precio):
        self._llantas = llantas
        self._color = color
        self._precio = precio
#Hacemos la clase moto
class Moto(Fabrica):
    #  mostrar la cantidad, color y precio
    def cantidad(self):
        print("La cantidad de llantas😶‍🌫️: {}\nEl color es🧐: {}\nEl precio es😃: {}".format(
            self._llantas, self._color, self._precio))
#hacemos la clase carro 
class Carro(Fabrica):
   
    def cantidad(self):
        print("La cantidad de llantas😶‍🌫️: {}\nEl color es🧐: {}\nEl precio es😃: {}".format(
            self._llantas, self._color, self._precio))

# Crear objeto tipo Moto
print("objeto📍 = moto")
moto = Moto(2, "Gris🦝", "Q.200")
moto.cantidad()

# Ahora el obtejo de tipo carro 
print("objeto📍 = carro")
carro = Carro(4, "Negro🦝", "Q.600")
carro.cantidad()