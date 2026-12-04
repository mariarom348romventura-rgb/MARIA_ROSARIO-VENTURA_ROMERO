class Pila:
    def __init__(self):
        self.dato=[]

    def push(self):
        numero=int(input("Ingresa un dato numerico:"))
        self.dato.append(numero)
        print("has ingresado correctamente")
    def pop(self):
        if len(self.dato)== 0:
            print("la pila esta vacia")
        else:
            numero=self.dato.pop()
            print("Numero eliminado",numero)

    def mostrar(self):
        print("La pila es:", self .dato)
P=Pila()

while True:
    print("Menu principal")
    print("1.-Insertar")
    print("2.-ELIMINAR")
    print("3.-Mostrar")
    print("4.-Salir")

    opcion=input("elige una opcion:")

    if opcion=="1":
        P.push()
    elif opcion=="2":
        P.pop()
    elif opcion=="3":
        P.mostrar()
    elif opcion=="4":
        print("Haz salido")
        break
    else:
        print("opcion invalida")

    
                

