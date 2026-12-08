"""Intentar eliminar un archivo y avisa si el archivo existe """
import os
try:
    #Busca el archibo en la carpeta de trabajo e intenta eliminarlo
    os.remove("borrador.txt")
except FileExistsError:
    print("El archivo ya no existe")
    


