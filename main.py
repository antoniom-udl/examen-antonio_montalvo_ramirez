from clases.areas import Areas

if __name__ == "__main__":
    a = Areas()
    
    print("¿Qué figura desea calcular?")
    print("1. Triángulo")
    print("2. Rectángulo")
    print("3. Círculo")
    opcion = input("Elija una opción (1, 2 o 3): ")

    if opcion == "1":
        a.leer_datos_triangulo()
        a.mostrar_resultado("triangulo")
    elif opcion == "2":
        a.leer_datos_rectangulo()
        a.mostrar_resultado("rectangulo")
    elif opcion == "3":
        a.leer_datos_circulo()
        a.mostrar_resultado("circulo")
    else:
        print("Opción no válida.")
