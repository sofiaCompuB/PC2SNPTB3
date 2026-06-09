# EJ4 SNPT
# Calcular después la suma, resta, multiplicación y división.

#Poner una letra con color

import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Sofia")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Mostrar texto rojo
print(Fore.RED + "Texto en color rojo😾" + Style.RESET_ALL)

print("sofia patzan😜")

#Creamos la clase calculadora
class Calculadora:
    # inicia el objeto 
    def __init__(self, num1, num2):
        # Atributos 
        self._num1 = num1  
        self._num2 = num2  # Almacena el segundo num

    # metodo de operaciones matematicas
    
    def suma(self):
        resultado = self._num1 + self._num2  
        print(f"El resultado de la suma es🐳: {self._num1} + {self._num2} = {resultado}")

    def resta(self):
        resultado = self._num1 - self._num2  # Resta los dos 
        print(f"El resultado de la resta es😃: {self._num1} - {self._num2} = {resultado}")

    def division(self):
        resultado = self._num1 // self._num2  # Division entera
        print(f"El resultado de la division es🐸 : {self._num1} // {self._num2} = {resultado}")

    def multiplicacion(self):
        resultado = self._num1 * self._num2  
        print(f"El resultado de la multi es🧐: {self._num1} * {self._num2} = {resultado}")


# Operacion de la suma con los valores
operacion = Calculadora(num1=30, num2=12)
operacion.suma()

# Operacion de resta con nuevos valores
operacion = Calculadora(num1=50, num2=15)
operacion.resta()

# Operacion de division  con nuevos valores
operacion = Calculadora(num1=100, num2=4)
operacion.division()

# Operacion de multi con nuevos valores (ejemplo: 9 y 6)
operacion = Calculadora(num1=9, num2=6)
operacion.multiplicacion()