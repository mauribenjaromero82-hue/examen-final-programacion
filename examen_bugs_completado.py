# ======================================================================
# UNIVERSIDAD SAN LORENZO (UNISAL) - Sede Ciudad del Este
# Carrera: Ing. en Informática | Curso: Primero | Turno: Noche
# Disciplina: Diseño de Algoritmos y Programación
# Examen Final / Práctico - Fecha: 16/12/2026
#
# Estudiante: Mauricio Benjamin Romero Román | C.I.: 5977927
# ======================================================================

def seccion1_estado_academico():
    print("\n=== SECCIÓN 1: Estado académico ===")
    nota = float(input("Ingrese la nota final de la materia (0 a 10): "))

    # CORREGIDO (Bug 1): sintaxis - se agregó ':' al final de la condición.
    if nota >= 4:
        print("Resultado: APROBADO")
    else:
        print("Resultado: REPROBADO")


def seccion2_promedio_ponderado():
    print("\n=== SECCIÓN 2: Promedio ponderado ===")
    print("Ponderación oficial: nota 1 = 10%, nota 2 = 30%, nota 3 = 60%")
    nota1 = float(input("Nota 1 (parciales): "))
    nota2 = float(input("Nota 2 (trabajos prácticos): "))
    nota3 = float(input("Nota 3 (examen final): "))

    # CORREGIDO (Bug 2): lógico - se aplicó también el 10% a la nota 1.
    promedio = nota1 * 0.10 + nota2 * 0.30 + nota3 * 0.60
    print("Promedio ponderado final:", promedio)


def seccion3_total_venta():
    print("\n=== SECCIÓN 3: Total de una venta ===")
    precio = float(input("Precio unitario del producto en Gs.: "))
    cantidad = int(input("Cantidad de unidades compradas: "))

    # CORREGIDO (Bug 3): ejecución - se convierten las entradas a números.
    total = precio * cantidad
    print("Total a pagar: Gs.", total)


def seccion4_lista_asistencia():
    print("\n=== SECCIÓN 4: Registro de asistencia ===")
    contador = 1

    while contador <= 5:
        nombre = input(f"Nombre del estudiante {contador} de 5: ")
        print("Registrado:", nombre)

        # CORREGIDO (Bug 4): lógico - se incrementa el contador para avanzar.
        contador += 1


def seccion5_venta_media():
    print("\n=== SECCIÓN 5: Venta media por artículo ===")
    cantidad = int(input("Cantidad de artículos vendidos hoy: "))
    total = float(input("Total facturado en Gs.: "))

    # CORREGIDO (Bug 5): ejecución - se evita dividir entre cero.
    if cantidad == 0:
        print("No se puede calcular la venta media: no se vendieron artículos.")
    else:
        venta_media = total / cantidad
        print("Venta media por artículo: Gs.", venta_media)


def seccion6_balota_ganadora():
    print("\n=== SECCIÓN 6: Balota ganadora de la rifa ===")
    numero_ganador = 7
    apuesta = int(input("Número de balota cantada por usted (1 a 90): "))

    # CORREGIDO (Bug 6): lógico - se comparan valores numéricos del mismo tipo.
    if apuesta == numero_ganador:
        print("¡Correcto! Esa balota es la ganadora.")
    else:
        print("Incorrecto: la balota ganadora fue la", numero_ganador)


def clasificar_cliente(puntos):
    if puntos >= 100:
        color = "Oro"
        descuento = 20
    elif puntos >= 50:
        color = "Plata"
        descuento = 10
    else:
        # CORREGIDO (Bug 7): lógico - se agregó la categoría Bronce para menos de 50 puntos.
        color = "Bronce"
        descuento = 0

    return color, descuento


def ejecutar_seccion7():
    print("\n=== SECCIÓN 7: Clasificación de clientes de la tienda ===")
    puntos = int(input("Puntos acumulados por el cliente: "))
    color, descuento = clasificar_cliente(puntos)
    print("Categoría:", color, "- Descuento:", descuento, "%")


def seccion8_mayor_numero():
    print("\n=== SECCIÓN 8: Mayor número de la lista ===")
    numeros = [-8, -3, -15, -1, -6]

    # CORREGIDO (Bug 8): lógico - se inicia con el primer elemento y funciona con negativos.
    mayor = numeros[0]

    for n in numeros:
        if n > mayor:
            mayor = n

    print("El mayor número de la lista es:", mayor)


def seccion9_stock_total():
    print("\n=== SECCIÓN 9: Stock total del depósito ===")
    numeros = [12, 5, 9, 20, 7]
    suma = 0

    # CORREGIDO (Bug 9): ejecución - los índices de una lista comienzan en 0.
    for i in range(len(numeros)):
        suma = suma + numeros[i]

    print("Stock total de los 5 productos:", suma)


def calcular_area_triangulo(base, altura):
    area = base * altura / 2

    # CORREGIDO (Bug 10): lógico - se devuelve el área calculada.
    return area


def ejecutar_seccion10():
    print("\n=== SECCIÓN 10: Área de un triángulo ===")
    base = float(input("Base del triángulo en cm: "))
    altura = float(input("Altura del triángulo en cm: "))
    area = calcular_area_triangulo(base, altura)
    print("El área calculada es:", area, "cm2")


def main():
    seccion1_estado_academico()
    seccion2_promedio_ponderado()
    seccion3_total_venta()
    seccion4_lista_asistencia()
    seccion5_venta_media()
    seccion6_balota_ganadora()
    ejecutar_seccion7()
    seccion8_mayor_numero()
    seccion9_stock_total()
    ejecutar_seccion10()

    print("\n=== FIN DEL PROGRAMA: las 10 secciones se ejecutaron ===")


if __name__ == "__main__":
    main()
