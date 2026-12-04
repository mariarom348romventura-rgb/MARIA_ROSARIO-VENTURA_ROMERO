class PilaEstatica:
    def __init__(self,capacidad):
        self.capacidad =capacidad
        self.pila=[]
    def push(self):
        if self.isFull():
            print("No se pueden agregar más elementos.")
            return
        elemento = input("Ingresa un elemento:")
        self.pila.append(elemento)
        print("Se agregó correctamente el elemento.")

        
    def peek(self):
        if self.isEmpty():
            print("La pila esta vacia,no hay un elemento en la cima:")
            return None
        else:
            return  self.pila[-1]       

    def isFull(self):
        return len(self.pila) == self.capacidad
    def isEmpty(self):
        return len(self.pila) == 0

    def pop(self):  
        if self.isEmpty():
            print("No se puede eliminar nada, la pila está vacía.")
            
            return None

        elemento_eli = self.pila.pop()
        print("Se ha eliminado correctamente:", elemento_eli)
        return elemento_eli

class PilaDinamica:
    def __init__(self):
        self.pila=[]

    def push1(self):
        nuevo_dato=input("Ingresa un nuevo dato:")
        self.pila.append(nuevo_dato)
        print("Apilado",nuevo_dato)

    def tamaño1(self):
        return len(self.pila)

    def isEmpty1(self):
        return len(self.pila) == 0

    def peek1(self):
        if self.isEmpty1():
          return "Esta vacia no hay datos"
        return self.pila[-1]


    def pop1(self):
        if self.isEmpty1():           
           print("La pila esta vacia,no se puede eliminar")          
           return None
        
        return self.pila.pop()

    
    def mostrar(self):
        print("La pila es:", self.pila)


class colaestatica:
    def __init__(self,capacidad):
        self.capacidad = capacidad
        self.cola = [None] * capacidad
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
            indice=(self.final -1) %self.capacidad
            print("El elemento final es:",self.cola[indice])


    def dequeue (self):
        if self.tamaño == 0:
            print("La cola esta vacia ,no puedes eliminar")
            return None

        elemento=self.cola [self.frente]
        self.cola[self.frente]= None
        self.frente=(self.frente +1)% self.capacidad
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


class colaDinamica:
    def __init__(self):
        self.cola = [] 
    def enqueue(self,elemento):
        self.cola.append(elemento)
        print("Se ha agregado correctamente")


    def front(self):
        if len(self.cola)==0:
            print("la cola esta vacia")

        else:
            print("El elemento en frente es:",self.cola[0])

    def rear(self):
        if len(self.cola)== 0:
            print("la cola esta vacia")
        
        else:
            print("El elemento final es:",self.cola[-1])


    def dequeue(self):
        if len(self.cola)==0:
            print("la cola esta vacia")
            return None
        eliminado= self.cola.pop(0)
        return eliminado       


    def mostrar(self):
        if len (self.cola) ==0:
            print("La cola esta vacia")
        else:
            print("la cola es",self.cola)   


while True:
    print("MENÚ PRINCIPAL ")
    print("1.- PILAS")
    print("2.- COLAS")
    print("3.- SALIR")

    opcion = input("Elige una opción: ")

    if opcion=="1":
     
      while True:
        print("MENÚ PILAs")
        print("1.- Pila estática")
        print("2.- Pila dinámica")
        print("3.- Salir")

        opcion = input("Elige una opción: ")
    

    
        if opcion == "1":

            capacidad=int (input("Ingresa la capacidad"))
            pila_estatica=PilaEstatica(capacidad)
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
                    pila_estatica.push()
                elif opcion == "2":
                    print("La cima de la pila es:", pila_estatica.peek())
                elif opcion== "3":
                    print("¿La pila está llena?:", pila_estatica.isFull())
                elif opcion== "4":
                    print("¿La pila está vacía?:", pila_estatica.isEmpty())
                elif opcion == "5":
                    pila_estatica.pop()
                elif opcion== "6":
                    break
                else:
                    print("VALOR INCORRECTO")

        elif opcion == "2":
         
            pila_dinamica=PilaDinamica()
            while True:
                print(" PILA DINAMICA")
                print("1.- Agregar")
                print("2.- Tamaño")
                print("3.- ¿Vacía?")
                print("4.- Cima")
                print("5.- Eliminar")
                print("6.- Volver")
                opcion= input("Elige una opción: ")

                if opcion == "1":
                    pila_dinamica.push1()
                elif opcion == "2":
                    print("El tamaño de la pila es:", pila_dinamica.tamaño1())
                elif opcion== "3":
                    print("¿La pila está vacía?:", pila_dinamica.isEmpty1())
                elif opcion== "4":
                
                    print("La cima de la pila es:", pila_dinamica.peek1())
                elif opcion == "5":
                    print("Se eliminó el elemento:", pila_dinamica.pop1())
                elif opcion== "6":
                    break
                else:
                    print("VALOR INCORRECTO")

        elif opcion == "3":
            print("Programa finalizado")
            break
        else:
            print("VALOR INCORRECTO")


    elif opcion=="2":

        while True:

            print("MENU COLAS")
            print("1.-Cola estatica")
            print("2.-Cola dinamica")
            print("3.-Salir")

            opcion=input("Elige una opcion:")

            if opcion=="1": 

                capacidad=int (input("Ingresa la capacidad"))
                mi_cola=colaestatica(capacidad) 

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
           
                        elemento=int (input("Ingresa un valor numerico:"))
                        mi_cola.enqueue(elemento)
                        print("Elemento insertado correctamente")

                    elif opcion=="2":
                        mi_cola.front()

                    elif opcion=="3":
                        mi_cola.rear()

                    elif opcion=="4":
                        eliminado=mi_cola.dequeue()
                        print("Elemento eliminado:",eliminado)

            
                    elif opcion=="5":
                        mi_cola.mostrar()

                    elif opcion=="6":
                        print("Haz salido")
                        break
                    else:
                        print("opcion invalida")
            
            elif opcion == "2":
                mi_cola = colaDinamica()

                while True:
                    print("Menu COLA DINAMICA")
                    print("1.-Agregar")
                    print("2.-Front")
                    print("3.-Rear")
                    print("4.-Eliminar")
                    print("5.-Mostrar")
                    print("6.-Salir")

                    opcion = input("SELECCIONA UNA OPCION: ")

                    if opcion == "1":
                        elemento = int(input("Ingresa un valor numerico: "))
                        mi_cola.enqueue(elemento)

                    elif opcion == "2":
                        mi_cola.front()

                    elif opcion == "3":
                        mi_cola.rear()

                    elif opcion == "4":
                        eliminado = mi_cola.dequeue()
                        print("Elemento eliminado:", eliminado)

                    elif opcion == "5":
                        mi_cola.mostrar()

                    elif opcion == "6":
                        print("Has salido")
                        break

                    else:
                        print("Opcion invalida")  

            elif opcion=="3":
                break 
            else:
                print("Opcion invalida")


