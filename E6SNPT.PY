# EJ6 SNPT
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

# Se crea la clase marino
class Marino():
    # clase principal
    def hablar(self): 
        #print del mensaje de la clase 
        print("Hola soy un animal marino!🐳")

class Pulpo(Marino):
   
    def hablar(self):
         #print del mensaje de la clase 
        print("Hola soy un pulpo!🐙")


class Foca(Marino):
    # Metodo modificado para la Foca
    # recibre un mensaje como parametro
    def hablar(self, mensaje):
        self.mensaje = mensaje
        print(mensaje)

# llamada de la clase marino 
marino = Marino()
marino.hablar()

#  llamada de la clase Pulpo
pulpo = Pulpo()
pulpo.hablar()

# Instancia y llamada de la clase Foca
foca = Foca()
 #print del mensaje de la clase 
foca.hablar("Hola soy una foca🦭!")

