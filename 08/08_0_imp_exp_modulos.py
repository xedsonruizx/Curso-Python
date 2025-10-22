# En Python, un módulo es un archivo que contiene definiciones de funciones, 
# clases y variables que se pueden utilizar en otros programas. 
# La importación de módulos nos permite acceder a la funcionalidad definida en otros archivos y reutilizar código de manera eficiente.
# Además, podemos crear nuestros propios módulos para organizar y modularizar nuestro código.

 
# NOTA 
# Python viene con una amplia biblioteca estándar de módulos que proporcionan funcionalidades adicionales. 
# Estos módulos están disponibles sin necesidad de instalarlos por separado.





# En este ejemplo, se importa el módulo math utilizando la declaración import. 
# Luego, se utiliza la función sqrt() del módulo math para calcular la raíz cuadrada de 25.

import math

resultado = math.sqrt(25)
print(resultado)  # Imprime 5.0


# También podemos importar funciones específicas de un módulo utilizando la sintaxis from módulo import función.

from math import sqrt


resultado = sqrt(25)
print(resultado)  # Imprime 5.0



# FUNCIONES Y CLASES DE MÓDULOS ESTANDAR

# math: Proporciona funciones matemáticas, como sqrt() (raíz cuadrada), sin() (seno), cos() (coseno), entre otras.
# Random: Ofrece funciones para generar números aleatorios, como random() (número aleatorio entre 0 y 1), randint() (número entero aleatorio en un rango), entre otras.
# datetime: Permite trabajar con fechas y horas, como datetime.now() (fecha y hora actual), datetime.date() (fecha), datetime.time() (hora), entre otras.


import random
import datetime

numero_aleatorio = random.randint(1, 10)
print(numero_aleatorio)  # Imprime un número entero aleatorio entre 1 y 10


fecha_actual = datetime.datetime.now()
print(fecha_actual)  # Imprime la fecha y hora actual