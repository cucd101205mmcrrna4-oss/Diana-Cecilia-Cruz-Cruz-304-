texto=input("¿Cuantos boletos nesecitas?")
try:
    cantidad=int(texto)
    print(f"Boletos solicitados:{cantidad}")
except ValueError:
    print(f"Escribe un numero entero")
print("Fin de el registro")