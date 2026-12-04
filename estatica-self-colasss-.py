class colaestatica:             
    def __init__(self,capacidad):
        self.capacidad = capacidad
        self.cola =[None] *capacidad 
        self.frente = 0
        self.final = 0
        self.tamaño = 0

    def enqueue(self,elemento):
         
        if self.tamaño ==self.capacidad:
            print("Error la cola esta llena")
            return False   

        self.cola [self.final] = elemento
        self.final=(self.final +1 )% self.capacidad
        self.tamaño +=1                   #se retorna en True no en false
        return True     #aunque se elimine el espacio queda ay
    
    def dequeue (self):
        if self.tamaño == 0:
            print("La cola esta vacia ,no puedes eliminar")
            return None

        elemento=self.cola [self.frente]
        self.cola[self.frente] = None
        self.frente=(self.frente +1) % self.capacidad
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


mi_cola=colaestatica(5)


while True:
    print("Menu principal")
    print("1.-Insertar")
    print("2.-Eliminar")
    print("3.-Mostrar")
    print("4.-Salir")      


    opcion=input("Elige una opcion:")

    if opcion=="1":
     
        numero=(input("Ingresa un dato numerico:"))
        if mi_cola.enqueue(numero):
            print("Elemento insertado correctamente")
    elif opcion=="2":
        eliminado=  mi_cola.dequeue()
        if eliminado is not None:
            print("Elemento eliminado:",eliminado)
    elif opcion=="3":
        mi_cola.mostrar()
    elif opcion=="4":
        print("Haz salido")
        break
    else:

        print("opcion invalida")
    