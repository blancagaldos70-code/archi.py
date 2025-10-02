def leer_directorio(nombre_archivo):
    campos = ['id', 'nombre', 'apellido', 'celular', 'fecha_nacimiento']
    directorio = []

    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            for linea in archivo:
                valores = linea.strip().split(';')
                if len(valores) == len(campos):
                    persona = dict(zip(campos, valores))
                    directorio.append(persona)
                else:
                    print(f"Advertencia: línea con datos incompletos ignorada: {linea.strip()}")
    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no se encontró.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")

    return directorio


def main():
    nombre_archivo = 'directorio.txt'
    directorio = leer_directorio(nombre_archivo)

    if directorio:
        print("Lista de personas:")
        for persona in directorio:
            print(persona)
    else:
        print("No se cargaron datos del directorio.")
if __name__ == "__main__":
    main()
