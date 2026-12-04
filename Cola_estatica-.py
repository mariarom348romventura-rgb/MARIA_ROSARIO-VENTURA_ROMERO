capacidad=3
cola= []

numeros=input("Ingresa un valor con espacio:")

separacion = numeros .split()


print("-----ENQUEUE-----")
for numero in numeros:
    if len(cola) == capacidad:
        print("ISFULL ¡Error! No puedes agregar",numero)
    else:
        cola.append(numero)
        print("Añadido",numero)


print("--------CONSULTANDO REAR Y FRONT---------")
if len (cola) == 0:
    print("ISEMPTY ! La cola esta vacia")
else:
    print("El primer elemento es",cola[0])
    print("El ultimo elemento es",cola[-1])


print ("-------------DEQUEUE------------------")
if len (cola)== 0:
    print("ISEMPTY la pila esta vacia")
else:
    eliminado= cola.pop(0)
    print("DEQUEUE eliminado:",eliminado)

print(cola)
