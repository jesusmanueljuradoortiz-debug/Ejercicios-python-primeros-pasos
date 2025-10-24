# ***** Programa de menú tipo DO WHILE *****

def mostrar_menu():
    """Muestra el menú de opciones por pantalla."""
    print("\n**** MENÚ PRINCIPAL ****")
    print("Digite la letra 'A' para Actualizar Sistema")
    print("Digite la letra 'E' para Eliminar Catálogo")
    print("Digite la letra 'C' para Crear Productos")
    print("Digite la letra 'S' para Salir del programa\n")


def procesar_opcion(letra):
    """Procesa la opción ingresada por el usuario."""
    if letra.upper() == 'A':
        print("Actualizando sistema...\n")
    elif letra.upper() == 'E':
        print("Eliminando catálogo...\n")
    elif letra.upper() == 'C':
        print("Creando productos...\n")
    elif letra.upper() == 'S':
        print("Finalizó con éxito.\n")
        return False  # Indica que el ciclo debe terminar
    else:
        print("Opción no válida. Intente de nuevo.\n")
    return True  # Mantiene el ciclo activo


def ejecutar_menu():
    """Controla el ciclo principal del programa (simula un DO WHILE)."""
    while True:
        mostrar_menu()
        letra = input("Seleccione una opción: ")
        if not procesar_opcion(letra):
            break
    print("El DO-WHILE ha finalizado.\n")


# ***** Código principal *****
ejecutar_menu()