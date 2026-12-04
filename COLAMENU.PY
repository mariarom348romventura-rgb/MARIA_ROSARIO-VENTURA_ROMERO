while True:
    print("Menu principal:")
    print("1.- Agregar")
    


    while True:

      opcion = input("SELECCIONA UNA OPCION: ")

      print("1.-Nombres")
      print("2.-Edades")
      print("3.-Animales")
      print("4.-Salir")
      break
    opcion=input("Ingresa una opcion:")   

    if opcion == "1":   
        cola=[]
        capacidad=int(input("Ingresa la capacidad:"))
        for i in range(capacidad):
            nombre=input("Ingresa un nombre:")
            cola.append(nombre)
            print(cola)
            


    elif opcion =="2":
        colaedad=[]
        capacidad2=int(input("Ingresa la capacidad:"))
        for i in range(capacidad2):
            edad=int(input("Ingresa una edad:"))
            colaedad.append(edad)
            print(colaedad)


    elif opcion =="3":
        colaanimales=[]
        capacidad4=int(input("Ingresa la capacidad:"))
        for i in range(capacidad4):
            animal=input("Ingresa un Animal:")
            colaanimales.append(animal)
            print(colaanimales)

    elif opcion =="4":
            print("Salir")        
            break

    else:
            print("OPCION INVALIDA")
    
        