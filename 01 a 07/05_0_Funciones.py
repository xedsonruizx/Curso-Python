# Las funciones son bloques de código reutilizables que nos permiten encapsular tareas específicas y ejecutarlas cuando sea necesario. 
# Las funciones nos ayudan a organizar nuestro código, evitar la repetición y hacer que nuestros programas sean más modulares y fáciles de mantener.



def saludo():
    print("¡Hola, mundo!")
saludo()  # Imprime "¡Hola, mundo!"



#Parámetros y argumentos

def saludo2(nombre):
    print(f"¡Hola, {nombre}!")

saludo2("Juan")  # Imprime "¡Hola, Juan!"
saludo2("María")  # Imprime "¡Hola, María!"


#Valores de retorno
def suma(a, b):
    return a + b


resultado = suma(3, 4)
print(resultado)  # Imprime 7


# Funciones anónimas (lambda)
# Python permite crear funciones anónimas o funciones lambda, que son funciones sin nombre definidas en una sola línea. 
# Se utilizan comúnmente para funciones pequeñas y concisas.
cuadrado = lambda x: x ** 2
print(cuadrado(5))  # Imprime 25





# Alcance de las variables (local vs. global)

def funcion():
    variable_local = 10
    print(variable_local)  # Accesible dentro de la función


variable_global = 20


def funcion2():
    print(variable_global)  # Accesible desde cualquier lugar


funcion()  # Imprime 10
funcion2()  # Imprime 20
print(variable_global)  # Imprime 20
print(variable_local)  # Genera un error, la variable no está definida en este alcance.



################################

#DOCUMENTACION DE FUNCIONES (docstrings)
# Es una buena práctica documentar nuestras funciones utilizando docstrings. 
# Los docstrings son cadenas de texto que describen el propósito, los parámetros y el valor de retorno de una función. 
# Se colocan inmediatamente después de la definición de la función y se encierran entre triples comillas dobles.

def area_rectangulo(base, altura):
    """
    Calcula el área de un rectángulo.


    Args:
        base (float): La base del rectángulo.
        altura (float): La altura del rectángulo.


    Returns:
        float: El área del rectángulo.
    """
    return base * altura

# Funciones con número variable de argumentos
# Python permite definir funciones que acepten un número variable de argumentos. 
# Esto se logra utilizando el operador * antes del nombre del parámetro.

def suma_variable(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total


print(suma_variable(1, 2, 3))  # Imprime 6
print(suma_variable(4, 5, 6, 7))  # Imprime 22