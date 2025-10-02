import sys
import os

def leer_contador(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        with open(nombre_archivo, 'w') as archivo:
            archivo.write('0')
        return 0

    try:
        with open(nombre_archivo, 'r') as archivo:
            contenido = archivo.read().strip()
        return int(contenido) if contenido else 0
    except Exception as e:
        print(f"Error leyendo el archivo: {e}")
        return None

def escribir_contador(nombre_archivo, valor):
    try:
        with open(nombre_archivo, 'w') as archivo:
            archivo.write(str(valor))
    except Exception as e:
        print(f"Error escribiendo el archivo: {e}")

def main():
    nombre_archivo = 'contador.txt'
    contador = leer_contador(nombre_archivo)
    if contador is None:
        return
    argumento = sys.argv[1] if len(sys.argv) > 1 else None

    if argumento == 'inc':
        contador += 1
        print(f"Contador incrementado: {contador}")
    elif argumento == 'dec':
        contador -= 1
        print(f"Contador decrementado: {contador}")
    else:
        print(f"Valor del contador: {contador}")

    escribir_contador(nombre_archivo, contador)

if __name__ == "__main__":
    main()
