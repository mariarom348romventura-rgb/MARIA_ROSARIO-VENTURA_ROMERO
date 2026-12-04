
 # Pila Estática
class PilaEstatica:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.items = []

    def push(self, dato):
        if len(self.items) < self.capacidad:
            self.items.append(dato)
            print("Elemento agregado:", dato)
        else:
            print(" La pila estática está llena.")

    def pop(self):
        if self.items:
            print("Elemento eliminado:", self.items.pop())
        else:
            print("La pila estática está vacía.")

    def mostrar(self):
        print("Pila Estática:", self.items)


#  Pila Dinámica
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


# Clase para la Pila Dinámica
class PilaDinamica:
    def __init__(self):
        self.tope = None

    def push(self, dato):
        nuevo = Nodo(dato)
        nuevo.siguiente = self.tope
        self.tope = nuevo
        print("Elemento agregado:", dato)

    def pop(self):
        if self.tope:
            eliminado = self.tope.dato
            self.tope = self.tope.siguiente
            print("Elemento eliminado:", eliminado)
        else:
            print(" La pila dinámica está vacía.")

    def mostrar(self):
        elementos = []
        actual = self.tope
        while actual:
            elementos.append(actual.dato)
            actual = actual.siguiente
        print("Pila Dinámica:", elementos)



# Menú Principal

def menu():
    pila_estatica = PilaEstatica(capacidad=5)  # capacidad fija
    pila_dinamica = PilaDinamica()

    while True:
        print("MENÚ PRINCIPAL ")
        print("1. Pila Estática")
        print("2. Pila Dinámica")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            submenu_pila(pila_estatica)
        elif opcion == "2":
            submenu_pila(pila_dinamica)
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print(" Opción inválida.")


# Submenú para operaciones de pila
def submenu_pila(pila):
    while True:
        print(" MENÚ PILA ")
        print("1. Push (Agregar)")
        print("2. Pop (Eliminar)")
        print("3. Mostrar")
        print("4. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            dato = input("Ingrese el dato: ")
            pila.push(dato)
        elif opcion == "2":
            pila.pop()
        elif opcion == "3":
            pila.mostrar()
        elif opcion == "4":
            break
        else:
            print(" Opción inválida.")


# 
# Programa principal

if __name__ == "__main__":
    menu()



# pila estática y dinámica

# Pila estática con lista
pila_estatica = []
capacidad = 5

# Pila dinámica con nodos
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

pila_dinamica = None  # tope de la pila dinámica

# Menú principal
while True:
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Usar pila estática")
    print("2. Usar pila dinámica")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        # Submenú estática
        while True:
            print("\n--- PILA ESTÁTICA ---")
            print("1. Push (Agregar)")
            print("2. Pop (Eliminar)")
            print("3. Mostrar")
            print("4. Volver")
            sub = input("Opción: ")

            if sub == "1":
                if len(pila_estatica) < capacidad:
                    dato = input("Ingrese dato: ")
                    pila_estatica.append(dato)
                else:
                    print(" Pila llena")
            elif sub == "2":
                if pila_estatica:
                    print("Eliminado:", pila_estatica.pop())
                else:
                    print(" Pila vacía")
            elif sub == "3":
                print("Contenido:", pila_estatica)
            elif sub == "4":
                break
            else:
                print("Opción inválida")

    elif opcion == "2":
        # Submenú dinámica
        while True:
            print("\n--- PILA DINÁMICA ---")
            print("1. Push (Agregar)")
            print("2. Pop (Eliminar)")
            print("3. Mostrar")
            print("4. Volver")
            sub = input("Opción: ")

            if sub == "1":
                dato = input("Ingrese dato: ")
                nuevo = Nodo(dato)
                nuevo.siguiente = pila_dinamica
                pila_dinamica = nuevo
            elif sub == "2":
                if pila_dinamica:
                    print("Eliminado:", pila_dinamica.dato)
                    pila_dinamica = pila_dinamica.siguiente
                else:
                    print("Pila vacía")
            elif sub == "3":
                elementos = []
                actual = pila_dinamica
                while actual:
                    elementos.append(actual.dato)
                    actual = actual.siguiente
                print("Contenido:", elementos)
            elif sub == "4":
                break
            else:
                print("Opción inválida")

    elif opcion == "3":
        print("Saliendo")
        break
    else:
        print("Opción inválida")
