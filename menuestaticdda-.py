cola=[]
class Colaestatica:
    def __init__(self,capacidad):
        self.capacidad = capacidad
        self.cola = [None] *capacidad
        self.frente = 0
        self.final = 0
        self.tamaño = 0

    def enqueue(self,elemento):
        if self.tamaño ==self.capacidad:
            print("Error la cola esta llena")
            return False 
        
        self.cola [self.final] = elemento
        self.final=(self.final +1 )% self.capacidad
        self.tamaño +=1                   
        return True  

    def front(self):
        if self.tamaño== 0:
            print("La cola esta vacia")
        else:
            print("El elemento del frente es:",self.cola[self.frente])


    def rear(self):
        if self.tamaño==0:
            print("La cola esta vacia")
        else:
            indice_final=( self .final-1)% self.capacidad
            print("El elemento final es:",self.cola [indice_final])


    def dequeue (self):
        if self.tamaño == 0:
            print("La cola esta vacia ,no puedes eliminar")
            return None

        elemento=self.cola [self.frente]
        elemento=self.cola[self.frente]=None
        self.frente=(self.frente+1)% self.capacidad
        self.tamaño -= 1
        return elemento

    def mostrar(self):
        if self.tamaño== 0:
            print("La cola esta vacia")
            return
        
        elementos=[]
        indice= self.frente

        for _ in range (self.tamaño):
            elementos.append(self.cola[indice])
            indice=(indice +1)% self.capacidad

        print("La cola ordenada es:",elementos)

capacidad=int(input("Ingresa la capacidad de la cola:"))
mi_cola=Colaestatica(capacidad)


while True:
        print("Menu COLA ESTATICA")
        print("1.-Agregar")
        print("2.-Front")
        print("3.-Rear")
        print("4.-Eliminar")
        print("5.-Mostrar")
        print("6.-Salir")

        opcion = input("SELECCIONA UNA OPCION: ")  
        if opcion == "1":
            numero=input("Ingresa un valor numerico:")
            if mi_cola.enqueue(numero):
                print("Elemento insertado correctamente")

        elif opcion=="2":
            mi_cola.front()
        elif opcion=="3":
            mi_cola.rear()

        elif opcion=="4":
            eliminado=  mi_cola.dequeue()
            print("Elemento eliminado:",eliminado)
        elif opcion=="5":
            mi_cola.mostrar()
        elif opcion=="6":
            print("Haz salido")
            break
        else:
            print("opcion invalida")
            