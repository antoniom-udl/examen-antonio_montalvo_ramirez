class Areas:
    def __init__(self):
        self.base = 0
        self.altura = 0
        self.radio = 0  

    def leer_datos_triangulo(self):
        print("=== Cálculo del área de un triángulo ===")
        self.base = float(input("Ingrese la base del triángulo: "))
        self.altura = float(input("Ingrese la altura del triángulo: "))

    def leer_datos_rectangulo(self):
        print("=== Cálculo del área de un rectángulo ===")
        self.base = float(input("Ingrese la base del rectángulo: "))
        self.altura = float(input("Ingrese la altura del rectángulo: "))

    def leer_datos_circulo(self):
        print("=== Cálculo del área de un círculo ===")
        self.radio = float(input("Ingrese el radio del círculo: "))

    def area_triangulo(self):
        return (self.base * self.altura) / 2

    def area_rectangulo(self):
        return self.base * self.altura

    def area_circulo(self):
        import math
        return math.pi * (self.radio ** 2)

    def mostrar_resultado(self, figura):
        if figura == "triangulo":
            print(f"El área del triángulo es: {self.area_triangulo():.2f}")
        elif figura == "rectangulo":
            print(f"El área del rectángulo es: {self.area_rectangulo():.2f}")
        elif figura == "circulo":
            print(f"El área del círculo es: {self.area_circulo():.2f}")
        else:
            print("Figura no reconocida.")
