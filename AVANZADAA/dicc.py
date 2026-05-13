class DirectorioTelefonico:
    def __init__(self):
        self.directorio = {}

    def insertar_contacto(self, numero, nombre):
        """Inserta un contacto usando el número de teléfono como clave."""
        self.directorio[numero] = nombre
        print(f"Contacto insertado: {numero} -> {nombre}")

    def buscar_por_numero(self, numero):
        """Busca un número y muestra el nombre asociado."""
        if numero in self.directorio:
            nombre = self.directorio[numero]
            print(f"Número {numero} pertenece a: {nombre}")
            return nombre
        else:
            print(f"Número {numero} no encontrado en el directorio.")
            return None

# Ejemplo de uso
if __name__ == "__main__":
    directorio = DirectorioTelefonico()

    while True:
        print("\n--- Directorio Telefónico ---")
        print("1. Insertar contacto")
        print("2. Buscar por número")
        print("3. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            numero = input("Ingrese el número de teléfono: ").strip()
            nombre = input("Ingrese el nombre: ").strip()
            directorio.insertar_contacto(numero, nombre)
        elif opcion == "2":
            numero = input("Ingrese el número a buscar: ").strip()
            directorio.buscar_por_numero(numero)
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")