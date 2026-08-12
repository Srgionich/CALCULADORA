from calculadora import calculator
from calculatorT import calculatorT
from CalculadoraE import calculadoraE

micalc = calculator()
micalcT = calculatorT()
micalcE = calculadoraE()

while True:

    print("\n1. suma. ")
    print("2. resta. ")
    print("3. multiplicacion. ")
    print("4. divicion. ")
    print("5. Potenciacion. ")
    print("6. funciones trigonometricas. ")
    print("7. funciones especiales. ")
    print("8. Maximo Comun Divisor. ")
    print("9. Minimo Comun Multiplo. ")
    print("10. Raiz. ")
    print("0. Salir. ")
    opcion = input("\nIngrese la operacion que desea realizar: ")

    if opcion == "1":

        micalc.num_1 = float(input("ingrese el primer numero: "))
        micalc.num_2 = float(input("ingrese el segundo numero: "))
        resultado = micalc.suma()
        print("resultado de la suma:", resultado)               #con la (,) une caracteres

    elif opcion == "2":

        micalc.num_1 = float(input("ingrese el primer numero: "))
        micalc.num_2 = float(input("ingrese el segundo numero: "))
        resultado = micalc.resta()                   #no es necesario las comillas en el numero
        print("resultado de la resta: ", resultado)

    elif opcion == "3":

        micalc.num_1 = float(input("ingrese el primer numero: "))
        micalc.num_2 = float(input("ingrese el segundo numero: "))
        resultado = micalc.multiplicacion()
        print("El resultado de la multiplicacion es:", resultado)

    elif opcion == "4":

        micalc.num_1 = float(input("ingrese el primer numero: "))
        micalc.num_2 = float(input("ingrese el segundo numero: "))
        resultado = micalc.divicion()
        print("El resultado de la divicion es:", resultado)

    elif opcion == "5":

        micalc.num_1 = float(input("ingrese el primer numero: "))
        micalc.num_2 = float(input("ingrese el segundo numero: "))
        resultado = micalc.potenciacion()
        print("El resultado de: ", micalc.num_1, "^", micalc.num_2, "es: ", resultado)

    elif opcion == "6":

        print("\n1. seno.")
        print("2. coseno.")
        print("3. tangente.")
        funcionA = input("\nSelecione la funcion trigonometrica. ")

        if funcionA == "1":

            micalcT.angulo = float(input("ingrese el angulo. "))
            resultado = micalcT.seno()
            print("El Seno de: ", micalcT.angulo, "es: ", resultado)

        elif funcionA == "2":

            micalcT.angulo = float(input("ingrese el angulo. "))
            resultado = micalcT.coseno()
            print("El Coseno de: ", micalcT.angulo, "es: ", resultado)

        elif funcionA == "3":

            micalcT.angulo = float(input("ingrese el angulo. "))
            resultado = micalcT.tangente()
            print("la Tangente de: ", micalcT.angulo, "es: ", resultado)

        else:

            print("Error. opcion no valida.")

    elif opcion == "7":

        print("\n1. Factorial.")
        print("2. Fibonacci.")
        print("3. IVA.")

        funcionB = input("\nSelecione la funcion: ")

        if funcionB == "1":

            micalcE.valor = int(input("ingrese el numero factorial: "))
            resultado = micalcE.factorial()
            print("El factorial de: ", micalcE.valor, "es: ", resultado)

        elif funcionB == "2":

            micalcE.valor = int(input("Ingrese el numero de la serie fibonacci: "))
            resultado = micalcE.fibonacci()
            print("El numero de la serie fibonacci en la posicion: ", micalcE.valor, "es: ", resultado)

        elif funcionB == "3":

            micalcE.valor = float(input("Ingrese el valor para calcular el IVA:"))
            resultado = micalcE.IVA()
            print("El IVA del valor: ", micalcE.valor, "es: ", resultado)

        else:

            print("Error. opcion no valida.")

    elif opcion == "8":
        
        micalc.num_1 = int(input("Ingrese el primer numero: "))
        micalc.num_2 = int(input("Ingrese el segundo numero: "))
        resultado = micalc.mcd()
        print("El Maximo Comun Divisor de: ", micalc.num_1, "y", micalc.num_2, "es: ", resultado)

    elif opcion == "9":
        
        micalc.num_1 = int(input("Ingrese el primer numero: "))
        micalc.num_2 = int(input("Ingrese el segundo numero: "))
        resultado = micalc.mcm()
        print("El Minimo Comun Multiplo de: ", micalc.num_1, "y", micalc.num_2, "es: ", resultado)

    elif opcion == "10":

        micalc.num_1 = float(input("Ingrese el numero: "))
        micalc.num_2 = float(input("Ingrese el indice de la raiz: "))
        resultado = micalc.raiz()
        print("La raiz de: ", micalc.num_1, "con indice", micalc.num_2, "es: ", resultado)

    elif opcion == "0":

        print("\nHasta la Proximaaa!.")
        break

    else:

        print("\nOpcion no valida.")