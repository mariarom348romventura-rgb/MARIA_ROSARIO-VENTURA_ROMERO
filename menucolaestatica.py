capacidad=5
cola= []

while True:
    print(" Menú Principal")
    print("1.- Agregar")
    print("2.- Consultar el primer elemento")
    print("3.- Consultar el ultimo elemento")
    print("4.- Eliminar")
    print("5.- Salir")
    

    opcion = input("Elige una opción: ")

    if opcion == "1":

      numeros=input("Ingresa un valor con espacio:")

      separacion = numeros .split()

      
      for numero in numeros:
        if len(cola) == capacidad:
            print("ISFULL ¡Error! No puedes agregar",numero)
        else:
            cola.append(numero)
            print("Añadido",numero)

    elif opcion =="2":
    
        print("---Consulta FRONT---")
        if len (cola) == 0:
            print("ISEMPTY ! La cola esta vacia")
        else:
            print("El primer elemento es",cola[0])


    elif opcion =="3":
        print("-------Consulta REART")
        if len (cola)==0:
            print("ISEMPTY ! La cola esta vacia")
        else:
             print("El ultimo elemento es",cola[-1])

    elif opcion=="4":

        print ("----DEQUEUE--------")
        if len (cola)== 0:
            print("ISEMPTY la pila esta vacia")
        else:
            eliminado= cola.pop(0)
        print("DEQUEUE eliminado:",eliminado)

        print(cola)

    elif opcion =="5":
            print("Salir")        
            break
        
    else:
        print("OPCION INVALIDA")
    