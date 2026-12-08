#Cecilia Cruz
def calcular ():
    num1=float(input("ingresa el primer numero:"))
    num2=float(input("ingresa el segundo numero:"))
    num3=float(input("ingresa el tercer numero:"))
    prom=(num1 + num2 + num3)/3
    print("promedio:",prom)
    if prom>10:
        raise ("El promedio no debe ser mayor a 10")
    calcular()
    print("Programa terminado")
    