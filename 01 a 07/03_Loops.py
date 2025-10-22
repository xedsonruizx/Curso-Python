edad = 15

if edad >= 18:
   print ("Eres mayor de edad.")

else:
   print ("eres menor de edad.")



# FOR

frutas = ["manzana", "banana", "naranja"]
for fruta in frutas:
    print(fruta)

# WHILE

contador = 0
while contador < 5:

    print(contador)
    contador += 1

# BRAKE
contador = 0
while True:
    print(contador)
    contador += 1
    if contador == 5:
        break


# CONTINUE = La instrucción continue se utiliza para saltar el resto del bloque de código dentro de un bucle y pasar a la siguiente iteración.

# En este ejemplo, el bucle for itera sobre los números del 0 al 9 utilizando la función range(). 
# Dentro del bucle, se verifica si el número es divisible por 2 utilizando el operador de módulo %.
# Si el número es divisible por 2 (es decir, si es par), se ejecuta la instrucción continue, 
# lo que hace que se salte el resto del bloque de código y se pase a la siguiente iteración del bucle. 
# Como resultado, solo se imprimirán los números impares.


for i in range(10):
    if i % 2 == 0:
        continue
    print(i)


# PASS = La instrucción pass es una operación nula que no hace nada. Se utiliza como marcador de posición cuando se requiere una instrucción sintácticamente, pero no se desea realizar ninguna acción.
for i in range(5):
    pass


