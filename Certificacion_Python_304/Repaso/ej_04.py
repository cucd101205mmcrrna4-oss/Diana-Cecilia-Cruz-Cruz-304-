def convertir_a_metros(texto):
    try:
        cm = float(texto)
    except ValueError:
        print("Error: Ingresa un valor numérico válido en centímetros.")
    else:
        metros = cm / 100
        print(f"{metros} m")

# Pruebas solicitadas en el ejercicio
convertir_a_metros("250")  # Muestra: 2.5 m (o 2.5)
convertir_a_metros("dos")  # Muestra: Error: Ingresa un valor numérico válido en centímetros.
