# Ejercicio 1
def ejercicio1():
    nombre = input("Introduce tu nombre: ")
    print("Hola, " + nombre + ".")


# Ejercicio 2
def ejercicio2():
    a = float(input("Introduce el primer número: "))
    b = float(input("Introduce el segundo número: "))
    print("Suma:", a + b)
    print("Resta:", a - b)
    print("Multiplicación:", a * b)
    if b != 0:
        print("División:", a / b)
    else:
        print("División: no se puede dividir entre cero")


# Ejercicio 3
def ejercicio3():
    base = float(input("Base: "))
    altura = float(input("Altura: "))
    print("El área del rectángulo es:", base * altura)


# Ejercicio 4
def ejercicio4():
    celsius = float(input("Temperatura en Celsius: "))
    fahrenheit = celsius * 9 / 5 + 32
    print(celsius, "ºC equivalen a", fahrenheit, "ºF")


# Ejercicio 5
def ejercicio5():
    nombre = input("Nombre: ")
    edad = input("Edad: ")
    ciudad = input("Ciudad: ")
    print("Hola, me llamo " + nombre + ", tengo " + edad + " años y vivo en " + ciudad + ".")


# Ejercicio 6
def ejercicio6():
    edad = int(input("Introduce tu edad: "))
    if edad >= 18:
        print("Eres mayor de edad.")
    else:
        print("Eres menor de edad.")


# Ejercicio 7
def ejercicio7():
    numero = float(input("Introduce un número: "))
    if numero > 0:
        print("El número es positivo.")
    elif numero < 0:
        print("El número es negativo.")
    else:
        print("El número es cero.")


# Ejercicio 8
def ejercicio8():
    numero = int(input("Introduce un número: "))
    if numero % 2 == 0:
        print("El número es par.")
    else:
        print("El número es impar.")


# Ejercicio 9
def ejercicio9():
    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))
    if a > b:
        print("El número mayor es", a)
    elif b > a:
        print("El número mayor es", b)
    else:
        print("Los dos números son iguales.")


# Ejercicio 10
def ejercicio10():
    nota = float(input("Introduce tu nota: "))
    if nota < 0 or nota > 10:
        print("Nota no válida")
    elif nota < 5:
        print("Suspenso")
    elif nota < 7:
        print("Aprobado")
    elif nota < 9:
        print("Notable")
    else:
        print("Sobresaliente")


# Ejercicio 11
def ejercicio11():
    precio = float(input("Precio: "))
    if precio > 100:
        final = precio - precio * 0.10
        print("Se aplica un descuento del 10 %.")
        print("Precio final:", final, "€")
    else:
        print("No se aplica ningún descuento.")
        print("Precio final:", precio, "€")


# Ejercicio 12
def ejercicio12():
    contrasena = "1234"
    intento = input("Introduce la contraseña: ")
    if intento == contrasena:
        print("Acceso permitido.")
    else:
        print("Contraseña incorrecta.")


# Ejercicio 13
def ejercicio13():
    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))
    operacion = input("Operación: ")
    if operacion == "+":
        print("Resultado:", a + b)
    elif operacion == "-":
        print("Resultado:", a - b)
    elif operacion == "*":
        print("Resultado:", a * b)
    elif operacion == "/":
        if b == 0:
            print("No se puede dividir entre cero.")
        else:
            print("Resultado:", a / b)
    else:
        print("Operación no válida.")


# Ejercicio 14
def ejercicio14():
    color = input("Color: ").lower()
    if color == "rojo":
        print("Debes detenerte.")
    elif color == "amarillo":
        print("Debes tener precaución.")
    elif color == "verde":
        print("Puedes avanzar.")
    else:
        print("El color no es válido.")


# Ejercicio 15
def ejercicio15():
    meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
             "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
    dias = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    numero = int(input("Introduce el número del mes: "))
    if numero >= 1 and numero <= 12:
        print(meses[numero - 1], "tiene", dias[numero - 1], "días.")
    else:
        print("Mes no válido.")


# Ejercicio 16
def ejercicio16():
    saldo = 1000
    opcion = 0
    while opcion != 4:
        print("1. Consultar saldo")
        print("2. Ingresar dinero")
        print("3. Retirar dinero")
        print("4. Salir")
        opcion = int(input("Elige una opción: "))
        if opcion == 1:
            print("Saldo actual:", saldo, "€")
        elif opcion == 2:
            cantidad = float(input("Cantidad a ingresar: "))
            if cantidad > 0:
                saldo = saldo + cantidad
                print("Ingreso realizado correctamente.")
                print("Saldo actual:", saldo, "€")
            else:
                print("Cantidad no válida.")
        elif opcion == 3:
            cantidad = float(input("Cantidad a retirar: "))
            if cantidad <= 0:
                print("Cantidad no válida.")
            elif cantidad > saldo:
                print("No tienes saldo suficiente.")
            else:
                saldo = saldo - cantidad
                print("Retirada realizada correctamente.")
                print("Saldo actual:", saldo, "€")
        elif opcion == 4:
            print("Gracias por usar el cajero.")
        else:
            print("Opción no válida.")


# Ejercicio 17
def ejercicio17():
    importe = float(input("Importe de la compra: "))
    if importe < 50:
        envio = 5
    elif importe < 100:
        envio = 2
    else:
        envio = 0
    print("Precio de la compra:", importe, "€")
    print("Gastos de envío:", envio, "€")
    print("Total:", importe + envio, "€")


# Ejercicio 18
def ejercicio18():
    edad = int(input("Edad: "))
    if edad < 5:
        precio = 0
    elif edad <= 17:
        precio = 5
    elif edad <= 64:
        precio = 10
    else:
        precio = 6
    print("Precio de la entrada:", precio, "€")


# Ejercicio 19
def ejercicio19():
    t1 = float(input("Tiempo corredor 1: "))
    t2 = float(input("Tiempo corredor 2: "))
    t3 = float(input("Tiempo corredor 3: "))
    print("Tiempo del primer corredor:", t1)
    print("Tiempo del segundo corredor:", t2)
    print("Tiempo del tercer corredor:", t3)
    menor = min(t1, t2, t3)
    ganadores = []
    if t1 == menor:
        ganadores.append("Corredor 1")
    if t2 == menor:
        ganadores.append("Corredor 2")
    if t3 == menor:
        ganadores.append("Corredor 3")
    if len(ganadores) == 1:
        print("Ganador:", ganadores[0])
    else:
        print("Hay empate entre:", " y ".join(ganadores))


# Ejercicio 20
def ejercicio20():
    a = float(input("Lado 1: "))
    b = float(input("Lado 2: "))
    c = float(input("Lado 3: "))
    if a == b and b == c:
        print("El triángulo es equilátero.")
    elif a == b or a == c or b == c:
        print("El triángulo es isósceles.")
    else:
        print("El triángulo es escaleno.")


# Ejercicio 21
def ejercicio21():
    sueldo = float(input("Sueldo bruto: "))
    if sueldo < 1000:
        porcentaje = 0
    elif sueldo <= 2000:
        porcentaje = 10
    else:
        porcentaje = 20
    descuento = sueldo * porcentaje / 100
    print("Sueldo bruto:", sueldo, "€")
    print("Impuesto:", porcentaje, "%")
    print("Descuento:", descuento, "€")
    print("Sueldo neto:", sueldo - descuento, "€")


# Ejercicio 22
def ejercicio22():
    a = float(input("Número 1: "))
    b = float(input("Número 2: "))
    c = float(input("Número 3: "))
    if a < b and a < c:
        if b < c:
            print("Orden:", a, "-", b, "-", c)
        else:
            print("Orden:", a, "-", c, "-", b)
    elif b < a and b < c:
        if a < c:
            print("Orden:", b, "-", a, "-", c)
        else:
            print("Orden:", b, "-", c, "-", a)
    else:
        if a < b:
            print("Orden:", c, "-", a, "-", b)
        else:
            print("Orden:", c, "-", b, "-", a)


# Ejercicio 23
def ejercicio23():
    total = int(input("Introduce los segundos: "))
    horas = total // 3600
    minutos = (total % 3600) // 60
    segundos = total % 60
    print(horas, "hora(s)")
    print(minutos, "minuto(s)")
    print(segundos, "segundo(s)")


# Ejercicio 24
def ejercicio24():
    secreto = 42
    intentos = 3
    acertado = False
    while intentos > 0 and not acertado:
        numero = int(input("Adivina el número: "))
        if numero == secreto:
            print("¡Has acertado!")
            acertado = True
        elif numero > secreto:
            print("El número secreto es menor.")
        else:
            print("El número secreto es mayor.")
        intentos = intentos - 1
    if not acertado:
        print("Has agotado los intentos. El número era", secreto)


# Ejercicio 25
def ejercicio25():
    producto = input("Producto: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))
    subtotal = precio * cantidad
    iva = subtotal * 0.21
    total = subtotal + iva
    print("Producto:", producto)
    print("Subtotal:", round(subtotal, 2), "€")
    print("IVA:", round(iva, 2), "€")
    print("Total:", round(total, 2), "€")


# Ejercicio 26
def ejercicio26():
    anio = int(input("Introduce un año: "))
    if (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0:
        print(anio, "→ Año bisiesto")
    else:
        print(anio, "→ No es bisiesto")


# Ejercicio 27
def ejercicio27():
    importe = float(input("Importe de la compra: "))
    descuento = 0
    if importe > 500:
        tarjeta = input("¿Tienes tarjeta de cliente? (si/no): ").lower()
        if tarjeta == "si":
            descuento = importe * 0.15
        else:
            descuento = importe * 0.05
    print("Precio original:", importe, "€")
    print("Descuento:", descuento, "€")
    print("Precio final:", importe - descuento, "€")


# Ejercicio 28
def ejercicio28():
    cantidad = int(input("Cantidad: "))
    restante = cantidad
    b50 = restante // 50
    restante = restante % 50
    b20 = restante // 20
    restante = restante % 20
    b10 = restante // 10
    restante = restante % 10
    b5 = restante // 5
    restante = restante % 5
    if b50 > 0:
        print(b50, "billete(s) de 50 €")
    if b20 > 0:
        print(b20, "billete(s) de 20 €")
    if b10 > 0:
        print(b10, "billete(s) de 10 €")
    if b5 > 0:
        print(b5, "billete(s) de 5 €")
    if restante > 0:
        print("Quedan", restante, "€ que no se pueden entregar con estos billetes.")


# Ejercicio 29
def ejercicio29():
    numero = int(input("Número: "))
    if numero >= 10 and numero <= 99:
        decenas = numero // 10
        unidades = numero % 10
        print("Decenas:", decenas)
        print("Unidades:", unidades)
        print("Suma:", decenas + unidades)
    else:
        print("El número no tiene dos cifras.")


# Ejercicio 30
def ejercicio30():
    puntuacion = 0
    print("¿Cuánto es 5 + 3?")
    if input() == "8":
        print("¡Correcto!")
        puntuacion = puntuacion + 1
    else:
        print("Incorrecto.")
    print("¿Cuál es la capital de España?")
    if input().lower() == "madrid":
        print("¡Correcto!")
        puntuacion = puntuacion + 1
    else:
        print("Incorrecto.")
    print("¿Cuántos días tiene una semana?")
    if input() == "7":
        print("¡Correcto!")
        puntuacion = puntuacion + 1
    else:
        print("Incorrecto.")
    print("¿Cuánto es 9 x 3?")
    if input() == "27":
        print("¡Correcto!")
        puntuacion = puntuacion + 1
    else:
        print("Incorrecto.")
    print("¿De qué color es el cielo despejado?")
    if input().lower() == "azul":
        print("¡Correcto!")
        puntuacion = puntuacion + 1
    else:
        print("Incorrecto.")
    print("Puntuación final: " + str(puntuacion) + "/5")


if __name__ == "__main__":
    ejercicio30()
