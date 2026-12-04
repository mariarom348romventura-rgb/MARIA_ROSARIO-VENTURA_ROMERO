nombre8 = []
def insertar():
 nombre5 = int(input("ingresa cuentos nombres quieres ingresar : "))
 for i in range(nombre5):
  nombre6 = input("Ingresa un nombre: ")
  nombre8.append(nombre6)


insertar()
print (nombre8)

edad2= []
def edad():
 edad4 = int(input("ingresa cuentas edades quieres ingresar: "))
 for i in range(edad4):
  edad3 = input("Ingresa una edad: ")
  edad2.append(edad3)


edad()
print (edad2)

carrera3= []
def carrera():
 carrera1 = int(input("ingresa cuantas carreras quieres ingresar: "))
 for i in range(carrera1):
  carrera5 = input("Ingresa una carrera: ")
  carrera3.append(carrera5)


carrera()
print (carrera3)


while True:
  print ("quieres agregar mas datos: ")
  print ("1.-si")
  print ("2.-no")

  opcion = (input("elige una opcion: "))

  if opcion =="1":
      insertar()
      edad()
      carrera()
      break
  elif opcion == "2":
     print (nombre8)
     print (edad2)
     print (carrera3)
  else:
     print ("error")
     break
print (nombre8)
print (edad2)
print (carrera3)