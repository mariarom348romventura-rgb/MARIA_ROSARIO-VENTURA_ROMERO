capacidad=4
cola=[]

def enqueue():
    global cola
    if len(cola) == capacidad:
        print("ISFULL ¡Error! No puedes agregar",)
    else:
        elemento=input("Ingrese el elemento a agregar:")
        cola.append(elemento)
        print("Añadido",elemento)

def dequeue():
    global cola
    if len (cola) == 0:
        print("ISEMPTY! Esta vacia, no puedes eliminar")

    else:
        eliminado= cola .pop (0)
        print("El eliminado es:",eliminado)

def mostrar_extremos():
    if len (cola)== 0:
        print("ISEMPTY! la cola esta vacia")
    else:
        print("El primer elemento es:",cola[0])
        print("El ultimo elemento es", cola [-1])


def mostrar():
    print("cola",cola)



while True:
    print(" Menú Principal")
    print("1.- Agregar")
    print("2.- mostrar extremos")
    print("3.- eliminar ")
    print("4.- mostrar cola")
    print("5.-Salir")

    
    opcion = input("Elige una opción: ")
       
    if opcion =="1":
        enqueue() 
       
    elif opcion =="2":
        mostrar_extremos()
       
    elif opcion =="3":
        dequeue()
       
    elif opcion =="4":
        mostrar()
    elif opcion =="5":
        print("Has salido")
       
        break
    else:
        print("OPCION INCORRECTA.")