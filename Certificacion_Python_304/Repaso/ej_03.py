def repartir(total, texto_personas):
    try:
        personas = int(texto_personas)
        return total / personas
    except ValueError:
        print("Escribe un entero")
        return None
    except ZeroDivisionError:
        print("Debe haber al menos una persona")
        return None

# Pruebas del ejercicio Ej_03.py
print(repartir(20, "5"))
print(repartir(20, "0"))
print(repartir(20, "5.5"))
