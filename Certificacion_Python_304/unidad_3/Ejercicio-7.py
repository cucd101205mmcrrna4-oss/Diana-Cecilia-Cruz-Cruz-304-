"""Demuestra como crar, verificar y eliminar un archivo de prueba"""
import os
from tempfile import TemporaryDirectory
#crear carpeta temporal que se limpia al salir del bloque whit 
with TemporaryDirectory() as carpeta:
    #construye la ruta de borador.txt dentro de la carpeta temporal
    ruta=os.path.join(carpeta, "borrador.txt")
    #El modo x crea un archivo nuevo y evita sobreescribirlo 
    with open(ruta,"x", encoding="utf-8") as archivo:
     archivo.write("Prueba de eliminacion")
#exist() compruba si la ruta existe e isfile() comrueba si el archivo existe
    print("Existe", os.path.exists(ruta))
    print("Es archivo", os.path.exists(ruta))
#el bloque with open() ya cerro el archivo ahora se puede eliminar
    os.remove(ruta)
    print("Aun exixte", os.path.exists(ruta))

