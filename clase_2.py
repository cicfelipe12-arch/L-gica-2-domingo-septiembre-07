# La variable de control, suma o condcion que regule el ciclo debe estar inicializada.

#x = 5
#while x > 0:
#    print(f"iteracion de x: {x}")
#    x = x - 1
#print("fin") # actualizador de la condicion.

#errores que generan un bucle infinito:

# No actualizar la condicion dentro del bucle.

# Colocar mal la condicion (siempr verdadera o siempre falsa)

# Cuando estamos comparando algo usando = en vez de ==, esto en python da error, oeri hay otros lenguajes donde funciona

# Lecturas no acotadas, uso de sentinelas.

# Un sentinela es un valor especial que indica  "terminar"

#texto = input("Escribe algo o 'fin' para terminar: ")

#while texto != "fin":
#    print(f"he leido lo siguiente: {texto}")
#    texto = input("Escribe algo 'fin´para terminar: ")
#print("listo")

#while tru y break

#while True:
#    n = int(input("numero(0 para terminar: )"))
#    if n == 0:
#        break
#    print(f"cuadrado {n * n}")
#print("terminado")

#sentinela con contadores y acumuladores.

#suma, conteo = 0 , 0

#while True:
#    dato = input("Monto (enter vacio para terminar): ")
#    if dato == "":
#        break
#    monto = float(dato)
#    suma = suma + monto
#    conteo = conteo + 1

#if conteo > 0:
#    print(f"El total es {suma} y el promedio es {suma/conteo}")

#else:
#    print("Joa, agregate nada mani.")
    
# Banderas o flags

# Una bandera es una variable booleana que recuerda si paso algo.

#encontrado = False
#while True:
#    palabra = input("Escriba una palabra o x para salir: ")
#    if palabra == "x":
#        break
#    if palabra == "python":
#        encontrado = True

#if encontrado:
#    print("Aparecio 'python' al menos una vez")
#else:
#    print("Nunca se escribio la palabra 'python'")

# Break y continue.
# Break frena el ciclo
# Continue: salta a la siguiente iteracion.

# Saltar numeros negativos y solo vamos a sumar nuemro positivos.

suma = 0

while True:
    n = int(input("Numero (0 corta): "))
    if n == 0:
        break
    if n < 0:
        print("eso no sirve, deme otro numero")
        continue
    suma = suma + n
print(f'la suma unicamente de los positivos es {suma}')


