def calcular(precio1, precio2, precio3):
    total = precio1 + precio2 + precio3
    print(f"El precio total a pagar es: ${total}")
    return calcular

def calcular_IVA (calcular):
    Total_con_IVA = total * 0.16
    print(f"Total con IVA:${calcular_IVA}")
    return calcular_IVA

def Ventatotal(calcular, calcular_IVA):
    Ventatotal = (calcular + calcular_IVA)
    print(f"Venta total: ${Ventatotal}")
    return Ventatotal

subtotal = calcular,(100,200,300)
iva=  calcular_IVA(subtotal)
Ventatotal(total, iva)
