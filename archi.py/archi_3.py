def contar_vocales(texto):
    vocales = 'aeiouAEIOU'
    return sum(char in vocales for char in texto)
def escribir_vocales_archivo(contador, nombre_archivo='vocales.txt'):
    try:
        with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
            archivo.write(f"El texto contiene {contador} vocales.")
        print(f"Resultado guardado en {nombre_archivo}")
    except Exception as e:
        print(f"Error escribiendo archivo: {e}")
def leer_cadena():
    texto = input("Ingrese una oración: ").strip()
    contador = contar_vocales(texto)
    print(f"La oración tiene {contador} vocales.")
    escribir_vocales_archivo(contador)
def leer_archivo():
    nombre_archivo = input("Ingrese el nombre del archivo con extensión: ").strip()
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            contenido = archivo.read()
        contador = contar_vocales(contenido)
        print(f"El archivo '{nombre_archivo}' tiene {contador} vocales.")
    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no se encontró.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")
def menu():
    opciones = {
        '1': leer_cadena,
        '2': leer_archivo,
        '3': lambda: print("¡Hasta luego!")
    }
    while True:
        print("\nMenú:")
        print("1. Leer cadena de caracteres")
        print("2. Leer archivo")
        print("3. Salir")
        opcion = input("Elija una opción: ").strip()

        if opcion in opciones:
            if opcion == '3':
                opciones[opcion]()
                break
            else:
                opciones[opcion]()
        else:
            print("Opción no válida.")
if __name__ == "__main__":
    menu()
