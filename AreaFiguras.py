import math
print("Area de figuras geometicas")
print("-----Menu-----")

def area_cuadrado(lado1, lado2):
    return  lado1 * lado2
    

def area_rectangulo(base, altura):
    return  base * altura

def area_triangulo(base, altura):
    return (base * altura) / 2
    

def area_circulo(radio):
    return math.pi * (radio**2)
    

def area_rombo(diagonal_mayor, diagonal_menor):
    return (diagonal_mayor * diagonal_menor) / 2
    

def area_trapecio(base_mayor, base_menor, altura):
    return  ((base_mayor + base_menor) * altura) / 2
    
def area_poligono_regular(perimetro, apotema):
    return (perimetro * apotema) / 2
    

while True:
    print("1-Cuadrado")
    print("2-Rectangulo")
    print("3-Triangulo")
    print("4-Cirulo")
    print("5-Rombo")
    print("6-Trapecio")
    print("7-Poligono regular")
    print("0-Cerrar\n")

    opcion = int(input("Elige una opción: "))

    if opcion == 1:
        lado1 = float(input("Ingrese el primer lado: "))
        lado2 = float(input("Ingrese el segundo lado: "))
        if  lado1 != lado2:
            print("datos erroneos")
        else:
            resultado = area_cuadrado(lado1, lado2)
            print(f"El area del cuadrado es: {resultado}\n")
    elif opcion == 2:
        lado1 = float(input("Ingrese la base: "))
        lado2 = float(input("Ingrese la altura: "))
        resultado = area_rectangulo(lado1, lado2)
        print(f"El area del rectagunolo es: {resultado}\n")
    elif opcion == 3:
        base = float(input("Ingresa la base: "))
        altura = float(input("Ingresa la altura: "))
        resultado = area_triangulo(base, altura)
        print (f"El area del triangulo es: {resultado}\n")
    elif opcion == 4:
        radio = float(input("ingresa el radio: "))
        resultado = area_circulo(radio)
        print(f"El area del ciruclo es: {round(resultado, 2)}\n")
    elif opcion == 5:
        diagonal_mayor = float(input("Ingresa la diagonal Mayor: "))
        diagonal_menor = float(input("Ingresa la diagonal Menor: "))
        resultado = area_rombo(diagonal_mayor, diagonal_menor)
        print(f"el area del rombo es {resultado}\n")
    elif opcion == 6:
        base_mayor = float(input("Ingresa la base mayor: "))
        base_menor = float(input("Ingresa la base menor: "))
        altura = float(input("ingresa la altura: "))
        resultado = area_trapecio(base_mayor, base_menor, altura)
        print(f"El area de trapecio es: {resultado}\n")
    elif opcion == 7:
        perimetro = float(input("Ingresa el perimetro: "))
        apotema = float(input("Ingresa la apotema: "))
        resultado = area_poligono_regular(perimetro, apotema)
        print(f"El area de poligono es: {resultado}\n")
    elif opcion == 0:
        break
