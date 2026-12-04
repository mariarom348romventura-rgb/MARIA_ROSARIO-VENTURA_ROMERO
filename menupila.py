
pila = []
capacidad_maxima = 5

def push():
    if isFull():
        print("No se pueden agregar más elementos.")
    else:
        elemento= input("Ingresa un nuevo elemento: ")
        pila.append(elemento)
        print("Se agregó correctamente el elemento.")

def isEmpty():
    return len(pila) == 0

def isFull():
    return len(pila) == capacidad_maxima

def peek():
    if isEmpty():
        print("La pila esta vacia,no hay un elemento en la cima:")
        return None
    else:
        return pila[-1]

def pop():  # eliminar
    if isEmpty():
        print("No se puede eliminar nada, la pila está vacía.")
        return None

    elemento_eli = pila.pop()
    print("Se ha eliminado correctamente:", elemento_eli)
    return elemento_eli

def mostrar():
    print("La pila es:", pila)

while True:
    print(" Menú Principal")
    print("1.- Ingresar")
    print("2.- ¿Pila vacía?")
    print("3.- ¿Pila llena?")
    print("4.- Cima de la pila")
    print("5.- Eliminar")
    print("6.- Mostrar")
    print("7.- Salir")

    opcion = input("Elige una opción: ")

    if opcion =="1":
        push()

    elif opcion =="2":
        print("¿La pila está vacía?:", isEmpty())

    elif opcion =="3":
        print("¿La pila está llena?:", isFull())

    elif opcion =="4":
        print("La cima de la pila es:", peek())

    elif opcion =="5":
        pop()
    elif opcion =="6":
        mostrar()

    elif opcion =="7":
        print("Programa finalizado.")
        break

    else:
        print("OPCION INCORRECTA.")
