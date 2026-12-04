pila=[]

pila.append(10)
pila.append(20)
pila.append(30)
print("La pila despues de apilar",pila)

if len(pila)>0:
    elemento=pila.pop()
    print("Elemento despilado",elemento)
    print("La pila actual es",pila)

if len (pila)>0:
    tope=pila[-1]
    print("La cima es",tope)

esta_vacia=len (pila) ==0
print("la pila esta vacia",esta_vacia)

tamaño=len(pila)
print("el tamaño es",tamaño)






