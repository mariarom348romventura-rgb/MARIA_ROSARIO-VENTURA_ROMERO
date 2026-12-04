capacidad_maxima =5
pila=[]
#elementos
#isempy
def isEpty():
    return len (pila ) == 0

def isFull():
    return len(pila)== capacidad_maxima

def push(elemento):
    if isFull():
        print("no se pueden agregar elementos")
    else:
        pila.append(elemento)
        print("se agrego correctamente el elemento")

def pop():
    if isEpty():
        print("No se puede eliminar nada")
        return None
    else:
        elemento_eli=pila.pop()
        print("Se ha eliminado correctamente",elemento_eli)
        return elemento_eli
    
def peek():
    if isEpty():
        print("La pila esta vacia,no hay un elemento en la cima:")
        return None
    else:
        return pila[-1]
print("¿la pila esta vacia?:",isEpty())
push(10)
push(20)
push(30)
push(40)
push(50)
print(pila)
print("¿La pila esta llena?",isFull())
print("La cima es:",peek())
pop()
print(pila)
