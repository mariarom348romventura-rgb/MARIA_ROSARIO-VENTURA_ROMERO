cola =[]
print("La cola inicial es",cola)

 #enqueue

dato=input("Ingresa valores separados por espacio:")
cola = dato.split()


#dequeue                  #metodo ,split   no se puede eliminar desde consola
eliminar=cola.pop(0)
print("Se elimino correctamente",eliminar)
print(cola)


eliminar1=cola.pop(0)
print("Se elimino correctamente",eliminar1)
print(cola)


if len(cola) == 0:
    print("la cola esta vacia")
else:
    print("Tiene elementos")
