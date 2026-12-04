pila=[]
capacidad_maxima = 5

def push():
    elemento =input("Ingresa un elemento:")
    if isFull():
        print("No se pueden agregar más elementos.")
    else:
        pila.append(elemento)
        print("Se agregó correctamente el elemento.")

def peek():
    if isEmpty():
        print("La pila esta vacia,no hay un elemento en la cima:")
        return None
    else:
        return pila[-1]       

def isFull():
    return len(pila) == capacidad_maxima

def isEmpty():
    return len(pila) == 0


def pop():  
    if isEmpty():
        print("No se puede eliminar nada, la pila está vacía.")
        return None

    elemento_eli = pila.pop()
    print("Se ha eliminado correctamente:", elemento_eli)
    return elemento_eli


def push1(pila):
    nuevo_dato=input("Ingresa un nuevo dato:")
    pila.append(nuevo_dato)
    print("Apilado",nuevo_dato)

def tamaño1(pila):
    return len(pila)

def isEmpty1(pila):
    return len(pila) == 0

def peek1(pila):
    if isEmpty1(pila):
        return "Esta vacia no hay datos"
    return pila[-1]


def pop1(pila):
    if isEmpty1(pila):           
        print("La pila esta vacia,no se puede eliminar")          
        return None
    return pila.pop()

       
while True:
    print("MENÚ PRINCIPAL ")
    print("1.- Pila estática")
    print("2.- Pila dinámica")
    print("3.- Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        while True:
            print("PILA ESTÁTICA ")
            print("1.- Agregar")
            print("2.- Cima")
            print("3.- ¿Llena?")
            print("4.- ¿Vacía?")
            print("5.- Eliminar")
            print("6.- Volver")

            opcion= input(" elige una Opción: ")

            if opcion== "1":
                push()
            elif opcion == "2":
                print("La cima de la pila es:", peek())
            elif opcion== "3":
                print("¿La pila está llena?:", isFull())
            elif opcion== "4":
                print("¿La pila está vacía?:", isEmpty())
            elif opcion == "5":
                pop()
            elif opcion== "6":
                break
            else:
                print("VALOR INCORRECTO")

    elif opcion == "2":
        while True:
            print(" Pila dinamica")
            print("1.- Agregar")
            print("2.- Tamaño")
            print("3.- ¿Vacía?")
            print("4.- Cima")
            print("5.- Eliminar")
            print("6.- Volver")
            opcion= input("Elige una opción: ")

            if opcion == "1":
                push1(pila)
            elif opcion == "2":
                print("El tamaño de la pila es:", tamaño1(pila))
            elif opcion== "3":
                print("¿La pila está vacía?:", isEmpty1(pila))
            elif opcion== "4":
                
                print("La cima de la pila es:", peek1(pila))
            elif opcion == "5":
                print("Se eliminó el elemento:", pop1(pila))
            elif opcion== "6":
                break
            else:
                print("VALOR INCORRECTO")

    elif opcion == "3":
        print(" final.")
        break
    else:
        print("VALOR INCORRECTO")
      