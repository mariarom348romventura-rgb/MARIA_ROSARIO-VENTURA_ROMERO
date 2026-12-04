#pila estatica
capacidad_maxima= 3#isempy,push,isfull
pila=[]

#ISEmPLY
if len(pila)== 0:
    print("Tu pila esta vacia")
#PUSH
elementos_agregados=[4,6,8]
for elemento in elementos_agregados:

#ISFULL
    if len(pila)==capacidad_maxima:
        print("No puedes agregar nada")
    else:
        pila.append(elemento)
        print("Se inserto el valor")
print (pila)

# verificamos estado de la pila    
if len (pila)    == capacidad_maxima:
    print("La pila alcanzo su capacidad maxima")
    #el elemento de la cima es el ultimo en entrar es el primero en salir
#PEEK/TOP
    if len (pila)> 0:
        cima = pila[-1]
        print("el elemento de la cima es:",cima)
#POP
if len (pila) ==0:
    print("No puedes eliminar nada,la pila esta vacia") #se debe de declarar una codn
else:     
    elementos_eliminados= pila.pop()
    print("El elemento eliminado es:",elementos_eliminados)
    print(pila)
