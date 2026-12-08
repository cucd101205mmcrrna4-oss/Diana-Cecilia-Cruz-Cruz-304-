texto= input("Divisor de 12:")
try:
    print(12 / int(texto))
except ValueError:
    print("Introduce solo enteros entero")
except ZeroDivisionError:
    print("El divisor debe ser diferente entre cero")
    