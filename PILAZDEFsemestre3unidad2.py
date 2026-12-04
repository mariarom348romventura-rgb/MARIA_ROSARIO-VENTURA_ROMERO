pila=[]



def isEpty(pila):
   return len(pila)==0

def push(pila,elemento):
    pila.append(elemento)
    print("Apilado",elemento)

def pop(pila):
    if isEpty(pila):       #apilado es insertar      
        print("La pila esta vacia,no se puede eliminar")          #Despilado es eliminar
        return None
    return  pila.pop()
def peek(pila):
    if isEpty(pila):
       return "Esta vacia no hay datos"
    return pila[-1]

def tamaño(pila):
    return len(pila)

push(pila,5)  #agregar con coma,no se le pone capacidad maxima 
push(pila,7) 
push(pila,9)
print("la pila esta vacia",isEpty(pila))
print("El tamaño de la pila es",tamaño(pila))
print("La cima es",peek(pila))
print("Despilado",pop(pila))
print("La pila es:",pila)
