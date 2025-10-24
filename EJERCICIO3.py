# ***** Programa para determinar si un número es par o impar *****

def pedir_numero():
    """Pide al usuario que digite un número entero."""
    num = int(input("Digite un número (0 para salir): "))
    return num


def verificar_paridad(num):
    """Determina si el número es par o impar."""
    if num % 2 == 0:
        print("El número es par.\n")
    else:
        print("El número es impar.\n")


def ejecutar_programa():
    """Controla el flujo principal (simula un DO WHILE)."""
    num = 1  # valor inicial diferente de cero
    while num != 0:
        num = pedir_numero()
        if num != 0:
            verificar_paridad(num)
    print("Finalizó el programa.\n")


# ***** Código principal *****
ejecutar_programa()