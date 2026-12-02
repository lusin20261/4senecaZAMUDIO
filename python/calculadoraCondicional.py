print("========================================")
print("          MI CALCULADORA                ")
print("========================================")

while True: 
    print("")
    print("¿Qué operación deseas realizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3. multiplicación")
    print("4. divición")
    print("5. salir")
    print("------------------------------------")

    opcion = input("Ingrsa una opción: ")

    if opcion == "1":
         num1 = input("Ingresa el primer número: ")
         num1 = int(num1)
         num2 = input("Ingresa el segundo número: ")
         num2 = int(num2)
         print("El resultado de la suma es: ", num1 + num2)

    elif opcion == "2":
         num1 = input("Ingresa el primer número: ")
         num1 = int(num1)
         num2 = input("Ingresa el segundo número: ")
         num2 = int(num2)
         print("El resultado de la resta es:",num1-num2)

    elif opcion == "3": 
         num1 = input("Ingresa el primer número")
         num1 = input
         print("¡Gracias por usar la calculadora!")
         break
    
    else:
        print("Opción incorrecta. Intenta nuevamente. ")

    #Aquí podemos agregar más operaciones, como multiplicación y divición.

print("=======================")
print("      ¡HASTA PRONTO!   ")
print("=======================")

