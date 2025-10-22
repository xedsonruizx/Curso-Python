# Para crear un módulo personalizado, simplemente creamos un nuevo archivo Python con el nombre deseado y definimos las funciones, 
# clases y variables que queremos incluir en el módulo. 
# or ejemplo, creamos un archivo (en el mismo directorio donde estamos ejecutando Python) 
# llamado mi_modulo.py con el siguiente contenido:


import modules.My_module as My_module
import modules.operaciones as operaciones
import modules.utilidades as utilidades

My_module.saludar("Juan")  # Imprime "Hola, Juan!"
resultado = My_module.calcular_suma(5, 3)
print(resultado)  # Imprime 8


resultado = operaciones.sumar(5, 3)
utilidades.imprimir_mensaje(f"El resultado de la suma es: {resultado}")


nombre = utilidades.obtener_nombre_usuario()
utilidades.imprimir_mensaje(f"Hola, {nombre}!")