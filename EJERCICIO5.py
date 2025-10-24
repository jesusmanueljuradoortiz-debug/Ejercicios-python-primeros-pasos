# ***** Programa que indica el nombre del mes según el número *****

def pedir_numero():
    """Solicita al usuario un número del 1 al 12."""
    num = int(input("Digite un número del 1 al 12: "))
    return num


def obtener_mes(num):
    """Devuelve el nombre del mes correspondiente al número."""
    match num:
        case 1:
            return "Enero"
        case 2:
            return "Febrero"
        case 3:
            return "Marzo"
        case 4:
            return "Abril"
        case 5:
            return "Mayo"
        case 6:
            return "Junio"
        case 7:
            return "Julio"
        case 8:
            return "Agosto"
        case 9:
            return "Septiembre"
        case 10:
            return "Octubre"
        case 11:
            return "Noviembre"
        case 12:
            return "Diciembre"
        case _:
            return "Número fuera de rango (debe ser del 1 al 12)."


def mostrar_resultado(mes):
    """Muestra el nombre del mes en pantalla."""
    print(f"El mes correspondiente es: {mes}")


# ***** Código principal *****
def main():
    numero = pedir_numero()
    mes = obtener_mes(numero)
    mostrar_resultado(mes)


# Llamada a la función principal
main()