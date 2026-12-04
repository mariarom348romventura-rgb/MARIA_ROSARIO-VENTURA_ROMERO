class PilaEstatica:
    def _init_(self, capacidad):
        self.capacidad = capacidad
        self.pila = []

    def push(self):
        if self.isFull():
            print("No se pueden agregar mas elementos (Pila llena).")
            return
        elemento = input("Ingresa un elemento: ")
        self.pila.append(elemento)
        print("Se agrego correctamente el elemento.")

    def peek(self):
        if self.isEmpty():
            print("La pila esta vacia, no hay un elemento en la cima.")
            return None
        else:
            return self.pila[-1]        

    def isFull(self):
        return len(self.pila) == self.capacidad

    def isEmpty(self):
        return len(self.pila) == 0

    def pop(self):  
        if self.isEmpty():
            print("No se puede eliminar nada, la pila esta vacia.")
            return None
        elemento_eli = self.pila.pop()
        print("Se ha eliminado correctamente:", elemento_eli)
        return elemento_eli

    def mostrar(self):
        if self.isEmpty():
            print("La pila esta vacia.")
        else:
            print("La pila estatica es:", self.pila)


class PilaDinamica:
    def _init_(self):
        self.pila = []

    def push1(self):
        nuevo_dato = input("Ingresa un nuevo dato: ")
        self.pila.append(nuevo_dato)
        print("Apilado:", nuevo_dato)

    def tamano1(self):
        return len(self.pila)

    def isEmpty1(self):
        return len(self.pila) == 0

    def peek1(self):
        if self.isEmpty1():
            return "Esta vacia, no hay datos"
        return self.pila[-1]

    def pop1(self):
        if self.isEmpty1():            
            print("La pila esta vacia, no se puede eliminar.")          
            return None
        return self.pila.pop()
    
    def mostrar(self):
        print("La pila dinamica es:", self.pila)


class ColaEstatica:
    def _init_(self, capacidad):
        self.capacidad = capacidad
        self.cola = [None] * capacidad
        self.frente = 0
        self.final = 0
        self.tamano = 0

    def enqueue(self, elemento):
        if self.tamano == self.capacidad:
            print("Error: La cola esta llena.")
            return False 
       
        self.cola[self.final] = elemento
        self.final = (self.final + 1) % self.capacidad
        self.tamano += 1    
        return True  

    def front(self):
        if self.tamano == 0:
            print("La cola esta vacia.")
        else:
            print("El elemento del frente es:", self.cola[self.frente])

    def rear(self):
        if self.tamano == 0:
            print("La cola esta vacia.")
        else:
            indice = (self.final - 1) % self.capacidad
            print("El elemento final es:", self.cola[indice])

    def dequeue(self):
        if self.tamano == 0:
            print("La cola esta vacia, no puedes eliminar.")
            return None

        elemento = self.cola[self.frente]
        self.cola[self.frente] = None
        self.frente = (self.frente + 1) % self.capacidad
        self.tamano -= 1
        return elemento

    def mostrar(self):
        if self.tamano == 0:
            print("La cola esta vacia.")
            return
        elementos = []
        indice = self.frente

        for _ in range(self.tamano):
            elementos.append(self.cola[indice])
            indice = (indice + 1) % self.capacidad

        print("La cola estatica ordenada es:", elementos)


class ColaDinamica:
    def _init_(self):
        self.cola = [] 

    def enqueue(self, elemento):
        self.cola.append(elemento)
        print("Se ha agregado correctamente.")

    def front(self):
        if len(self.cola) == 0:
            print("La cola esta vacia.")
        else:
            print("El elemento en frente es:", self.cola[0])

    def rear(self):
        if len(self.cola) == 0:
            print("La cola esta vacia.")
        else:
            print("El elemento final es:", self.cola[-1])

    def dequeue(self):
        if len(self.cola) == 0:
            print("La cola esta vacia.")
            return None
        return self.cola.pop(0)        

    def mostrar(self):
        if len(self.cola) == 0:
            print("La cola esta vacia.")
        else:
            print("La cola dinamica es:", self.cola)


# Menus ejecutados directamente a nivel global
while True:
    print("=== MENU PRINCIPAL ===")
    print("1.- PILAS")
    print("2.- COLAS")
    print("3.- Salir")

    opcion_principal = input("Elige una opcion: ")

    if opcion_principal == "1":
        while True:
            print("--- MENU PILAS ---")
            print("1.- Pila estatica")
            print("2.- Pila dinamica")
            print("3.- Volver")

            opcion_pilas = input("Elige una opcion: ")

            if opcion_pilas == "1":
                capacidad = int(input("Ingresa la capacidad: "))
                pila_estatica = PilaEstatica(capacidad)
                while True:
                    print("--- PILA ESTATICA ---")
                    print("1.- Agregar")
                    print("2.- Cima")
                    print("3.- ¿Llena?")
                    print("4.- ¿Vacia?")
                    print("5.- Eliminar")
                    print("6.- Mostrar")
                    print("7.- Volver")

                    op_pe = input("Elige una opcion: ")
                    if op_pe == "1":
                        pila_estatica.push()
                    elif op_pe == "2":
                        print("La cima de la pila es:", pila_estatica.peek())
                    elif op_pe == "3":
                        print("¿La pila esta llena?:", pila_estatica.isFull())
                    elif op_pe == "4":
                        print("¿La pila esta vacia?:", pila_estatica.isEmpty())
                    elif op_pe == "5":
                        pila_estatica.pop()
                    elif op_pe == "6":
                        pila_estatica.mostrar()
                    elif op_pe == "7":
                        break
                    else:
                        print("VALOR INCORRECTO")

            elif opcion_pilas == "2":
                pila_dinamica = PilaDinamica()
                while True:
                    print("--- PILA DINAMICA ---")
                    print("1.- Agregar")
                    print("2.- Tamano")
                    print("3.- ¿Vacia?")
                    print("4.- Cima")
                    print("5.- Eliminar")
                    print("6.- Mostrar")
                    print("7.- Volver")
                    
                    op_pd = input("Elige una opcion: ")
                    if op_pd == "1":
                        pila_dinamica.push1()
                    elif op_pd == "2":
                        print("El tamano de la pila es:", pila_dinamica.tamano1())
                    elif op_pd == "3":
                        print("¿La pila esta vacia?:", pila_dinamica.isEmpty1())
                    elif op_pd == "4":
                        print("La cima de la pila es:", pila_dinamica.peek1())
                    elif op_pd == "5":
                        pila_dinamica.pop1()
                    elif op_pd == "6":
                        pila_dinamica.mostrar()
                    elif op_pd == "7":
                        break
                    else:
                        print("VALOR INCORRECTO")

            elif opcion_pilas == "3":
                break
            else:
                print("VALOR INCORRECTO")

    elif opcion_principal == "2":
        while True:
            print("--- MENU COLAS ---")
            print("1.- Cola estatica")
            print("2.- Cola dinamica")
            print("3.- Volver")

            opcion_colas = input("Elige una opcion: ")

            if opcion_colas == "1": 
                capacidad = int(input("Ingresa la capacidad: "))
                mi_cola_est = ColaEstatica(capacidad) 

                while True:
                    print("--- COLA ESTATICA ---")
                    print("1.- Agregar")
                    print("2.- Front")
                    print("3.- Rear")
                    print("4.- Eliminar")
                    print("5.- Mostrar")
                    print("6.- Volver")
        
                    op_ce = input("Selecciona una opcion: ")  
                    if op_ce == "1":
                        elemento = int(input("Ingresa un valor numerico: "))
                        mi_cola_est.enqueue(elemento)

                    elif op_ce == "2":
                        mi_cola_est.front()

                    elif op_ce == "3":
                        mi_cola_est.rear()

                    elif op_ce == "4":
                        mi_cola_est.dequeue()

                    elif op_ce == "5":
                        mi_cola_est.mostrar()

                    elif op_ce == "6":
                        break
                    else:
                        print("Opcion invalida")
            
            elif opcion_colas == "2":
                mi_cola_din = ColaDinamica()

                while True:
                    print("--- COLA DINAMICA ---")
                    print("1.- Agregar")
                    print("2.- Front")
                    print("3.- Rear")
                    print("4.- Eliminar")
                    print("5.- Mostrar")
                    print("6.- Volver")

                    op_cd = input("Selecciona una opcion: ")
                    if op_cd == "1":
                        elemento = int(input("Ingresa un valor numerico: "))
                        mi_cola_din.enqueue(elemento)

                    elif op_cd == "2":
                        mi_cola_din.front()

                    elif op_cd == "3":
                        mi_cola_din.rear()

                    elif op_cd == "4":
                        mi_cola_din.dequeue()

                    elif op_cd == "5":
                        mi_cola_din.mostrar()

                    elif op_cd == "6":
                        break

                    else:
                        print("Opcion invalida")  

            elif opcion_colas == "3":
                break 
            else:
                print("Opcion invalida")

    elif opcion_principal == "3":
        print("Programa finalizado. ¡Hasta luego!")
        break
    else:
        print("VALOR INCORRECTO")