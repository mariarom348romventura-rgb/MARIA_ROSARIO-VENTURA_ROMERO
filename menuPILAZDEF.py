
pila=[]

def isEmpty(pila):
   return len(pila) == 0


def push(pila):
    nuevo_dato= input("Ingresa un nuevo dato:")
    pila.append(nuevo_dato)
    print("Apilado",nuevo_dato)

def pop(pila):
    if isEmpty(pila):           
        print("La pila esta vacia,no se puede eliminar")          
        return None
    return pila.pop()

def peek(pila):
    if isEmpty(pila):
       return "Esta vacia no hay datos"
    return pila[-1]

def tamaño(pila):
    return len(pila)

def mostrar():
    print("La lista de pila es:",pila)
while True:
        print("Menu principal:")
        print("1.-Vacio")
        print("2.-Agregar")
        print("3.-Eliminar")
        print("4.-Cima")
        print("5.-Tamaño")
        print("6.-Mostrar")

        opcion = input("Elige una opcion: ")

        if opcion == "1":
         print("la pila esta vacia",isEmpty(pila))
       
        elif opcion == "2":
         push(pila)
        
          
        elif opcion == "3":
          print("Se elimino el elemento:", pop(pila))
         
        
        elif opcion == "4":
            print("El tamaño de la pila es",tamaño(pila))
           
        elif opcion =="5":
           print("La pila es:",pila)

           print("Programa finalizado.")
           break
        else:
           print("VALOR INCORRECTO")