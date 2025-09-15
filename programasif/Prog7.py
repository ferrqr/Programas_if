#Programa 7
#Maria Fernanda Quintero Ramirez
cant=int(input("Ingresa la cantidad de articulos: "))
precio=float(input("Ingresa el precio de cada articulo: "))
total=precio*cant
if total>=500:
    desc=total*0.20
else:
    desc=total*0.10
tot=total-desc
print("La cantidad final restando descuento es: ", tot)
print("Fin del programa")