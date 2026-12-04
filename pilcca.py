pila=[]
elemento = input("Ingresa un elemento:")
pila.append(elemento)
print("Se agregó correctamente el elemento.")



def pop(pila):  
        if pila.isEmpty():
            print("No se puede eliminar nada, la pila está vacía.")
            
            return None

        elemento_eli = pila.pila.pop()
        print("Se ha eliminado correctamente:", elemento_eli)
        return elemento_eli