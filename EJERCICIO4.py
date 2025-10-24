# ***** Programa para sumar una cantidad de números *****

def pedir_cantidad():
    """Solicita al usuario cuántos números desea sumar."""
    cantidad = int(input("Digite la cantidad de números que desea sumar: "))
    return cantidad


def sumar_numeros(cantidad):
    """Solicita los números y devuelve la suma total."""
    suma = 0
    for i in range(cantidad):
        numero = int(input(f"Digite el número {i+1}: "))
        suma += numero
    return suma


def mostrar_resultado(suma):
    """Muestra la suma total de los números ingresados."""
    print(f"\nLa sumatoria total es: {suma}")


# ***** Código principal *****
def main():
    cantidad = pedir_cantidad()
    total = sumar_numeros(cantidad)
    mostrar_resultado(total)


# Llamada a la función principal
main()