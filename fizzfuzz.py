for numero in range(1, 101):
     if numero % 3 == 0 and numero % 5 == 0:
          print("FizzFuzz")
     elif numero % 3 == 0:
          print("Fizz")
     elif numero % 5 == 0:
          print("Fuzz")
     else:
          print(numero)