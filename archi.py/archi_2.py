def contar_palabras_y_coincidencias(nombre_archivo, palabra_buscar):
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            contenido = archivo.read().lower()
    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no se encontró.")
        return None, None
    except Exception as e:
        print(f"Ocurrió un error: {e}")
        return None, None

    palabras = contenido.split()
    total_palabras = len(palabras)
    coincidencias = palabras.count(palabra_buscar.lower())
    return total_palabras, coincidencias


def main():
    nombre_archivo = input("Ingrese el nombre del archivo que desea leer: ").strip()
    palabra_buscar = input("Ingrese la palabra a buscar: ").strip()

    total_palabras, coincidencias = contar_palabras_y_coincidencias(nombre_archivo, palabra_buscar)

    if total_palabras is not None and coincidencias is not None:
        print("**Resumen del Archivo**")
        print(f"* Total de palabras: **{total_palabras}**")
        print(f"* Coincidencias de '{palabra_buscar}': **{coincidencias}**")


if __name__ == "__main__":
    main()