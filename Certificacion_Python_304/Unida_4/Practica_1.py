def minutos_a_horas(minutos):
    return minutos/60
try:
    minutos = float(input("Ingresa los minutos:"))
    if minutos <0:
        raise ValueError("NO NEGATIVOS")
    horas = minutos_a_horas(minutos)
except ValueError:
    print(f"Numero no valido")
except:
    print("ERROR")
else:
    print(minutos, "minutos=", horas, "horas")
finally:
    print("Proseso terminado")