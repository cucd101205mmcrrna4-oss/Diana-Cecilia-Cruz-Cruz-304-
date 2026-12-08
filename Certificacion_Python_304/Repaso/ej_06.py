def validar_edad(edad):
    if edad < 0 or edad > 120:
        raise ValueError("la edad deve de estar entre 20 y 120")
    return edad 
edades = [0,120,121]
for edad in edades:
    try:
        resultado = validar_edad(edad)
        print("Edad valida:, e")
    except ValueError as e:
        print("Error:", e)
        