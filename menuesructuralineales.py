     
pila=[]
    
capacidad_maxima =int(input("Ingresa la capacidad:"))

def isEmpty():
    return len (pila ) == 0

def isFull():
        return len(pila)==capacidad_maxima

def push(elemento):
        if isFull():
            print("no se pueden agregar elementos")
        else:
            pila.append(elemento)
        print("se agrego correctamente el elemento")

def pop():
      if isEmpty():
        print("No se puede eliminar nada")
        return None
      else:
        elemento_eli=pila.pop()
        print("Se ha eliminado correctamente",elemento_eli)
        return elemento_eli
    
def peek():
      if isEmpty():
        print("La pila esta vacia,no hay un elemento en la cima:")
        return None
      else:
        return pila[-1]


def mostrar():
    print("La lista de pila es:",pila)

while True:
        print("Menu principal:")
        print("1.-vacio")
        print("2.-lleno")
        print("3.-agregar")
        print("4.-eliminar")
        print("5.-cima")

        opcion = input("Elige una opcion: ")

        if opcion == "1":
          print("la pila esta llena:",  isEmpty())
        elif opcion == "2":
            print("la pila esta vacia",isFull())
        elif opcion == "3":
            elemento=int(input("Ingresa un numero:"))
            print("se agrego a la pila",push(elemento))
        elif opcion == "4":
            print("se elimino de la pila",pop())
        elif opcion == "5":
            print("la cima es",peek())
        elif opcion =="6":
            mostrar()
        
            print("Programa finalizado.")
            break
        else:
         print("VALOR INCORRECTO")