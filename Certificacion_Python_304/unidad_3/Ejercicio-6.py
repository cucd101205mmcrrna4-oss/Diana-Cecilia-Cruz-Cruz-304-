with open("Asistentes.txt","r", encoding="utf=8") as archivo:
    #lee solo la primera linea
    primera = archivo.readline()
    print("Primera linea:", repr(primera))
    #lee todo lo que queda y lo devuelve en una sola cadena
    resto = archivo.read()
    print("texto restante:",repr(resto))
    #el cursor ya esta en ele final del archivo
    print("Lectura al final:",repr(archivo.readiline()))
    #regresar al cursor de inicio para leer otra vez.
    archivo.seek(0)
    #recorre las lineas una por una.
    for linea in archivo:
        print(linea.rstrip("\n"))

