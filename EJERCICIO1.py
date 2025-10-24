# ************** Programa para identificar si un número es positivo, negativo o neutro **************

def pedir_numero():
    """Solicita un número al usuario y lo convierte a entero."""
    numero = int(input("Digite un número: "))
    return numero


def identificar_numero(numero):
    """Identifica si el número es positivo, negativo o neutro."""
    if numero > 0:
        return "El número es positivo."
    elif numero == 0:
        return "El número es neutro."
    else:
        return "El número es negativo."


def mostrar_resultado(resultado):
    """Muestra el resultado en pantalla."""
    print(resultado)


# ************** Código principal **************
def main():
    numero = pedir_numero()
    resultado = identificar_numero(numero)
    mostrar_resultado(resultado)


# Llamada a la función principal
main()