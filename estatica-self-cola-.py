class Colaestatica:                   
    def __init__(self,capacidad):
        self.capacidad= capacidad
        self.cola =[None] *capacidad
        self.frente = 0
        self.final = 0
        self.tamaño = 0

    def enqueue(self,elemento):
        if self.tamaño ==self.capacidad:
            print("Error la cola esta llena")
            return False   

        self.cola [self.final]= elemento
        self.final=(self.final +1)% self.capacidad
        self.tamaño+=1                   #se retorna en True no en false
        return True                             #aunque se elimine el espacio queda ay

    def dequeue (self):
        if self.tamaño == 0:
            print("La cola esta vacia ,no puedes eliminar")
            return None

        elemento=self.cola [self.final]
        elemento=self.cola[self.frente]=None
        self.frente=(self.final+1)% self.capacidad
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
        

mi_cola= Colaestatica(3)   
mi_cola.enqueue("A") 
mi_cola.enqueue("B")
mi_cola.enqueue("C")
mi_cola.enqueue("D")
mi_cola.mostrar()



print("El elemento elemento eliminado es:",mi_cola.dequeue())
mi_cola.mostrar()
mi_cola.enqueue("Z")
mi_cola.mostrar()

print("El elemento elemento eliminado es:",mi_cola.dequeue())
mi_cola.mostrar()

