#Para crear una tupla, encierra los elementos entre paréntesis:
punto = (3, 4)

print(punto[0])  # Imprime 3

print(punto[1])  # Imprime 4


#METODOS DE TUPLA -> OBJETOS
# count(elemento): devuelve el número de veces que aparece un elemento en la tupla. 
# index(elemento): devuelve el índice de la primera aparición de un elemento en la tupla. Opcionalmente, se puede especificar el inicio y fin de la búsqueda. 
# len(tupla): aunque no es un método de tupla propiamente dicho, esta función incorporada devuelve la longitud de la tupla.

mi_tupla = (1, 2, 3, 2, 4, 2) 


print (mi_tupla.index(2))   # Salida: 1

print (mi_tupla.index(2, 2))   #Salida: 3   Inicia busqueda en el indice 2

print (mi_tupla.index(2, 2, 4))   #Salida: 3  Inicia busqueda en el indice 2 y termina en el 4