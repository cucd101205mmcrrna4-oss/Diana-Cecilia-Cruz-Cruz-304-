def convertir(texto):
    try:
        return int(texto)
    finally:
        print("Fin de la conversión")

print(convertir("8"))
