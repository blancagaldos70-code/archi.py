def mostrar_menu():
  """Muestra las opciones del menú al usuario."""
  print("\n--- Menú del Sistema de Registro de Películas ---")
  print("1. Agregar película")
  print("2. Buscar película")
  print("3. Listar todas las películas")
  print("4. Salir")
  print("---------------------------")

def main():
  """Bucle principal del sistema de registro de películas."""
  while True:
    mostrar_menu()
    opción = input("Ingresa tu opción: ")
    if opción == '1':
      agregar_película()
    elif opción == '2':
      buscar_película()
    elif opción == '3':
      listar_peliculas()
    elif opción == '4':
      print("Saliendo del programa.")
      break
    else:
      print("Opción no válida. Por favor, intenta de nuevo.")
    main()