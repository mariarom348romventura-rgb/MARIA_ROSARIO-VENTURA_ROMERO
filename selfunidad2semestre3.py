#self:sirve para que los metodos puedan acceder a los datos y funciones de la
class pila:
    def  __init__(self):  # Dos guiones en  cada lado (__init__ )
                              #init activa la funcion self
        self.elementos = []

    def push(self,dato):  #siempre lleva self
        self.elementos.append(dato)

    def mostrar(self):
        print (self.elementos)

pl=pila()

pl.push(10)
pl.push(20)

pl.mostrar()
