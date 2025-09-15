#Programa 8
#Maria Fernanda Quintero Ramirez
dt=int(input("Ingrese dias trabajados: "))
pd=float(input("Ingrese pago por dia: "))
ps=dt*pd
res=(input("Trabajo dias extras? Si/No: "))
if res=="Si":
    de=int(input("Ingrese dias extras trabajados: "))
    pe=de*pd
    ste=ps+pe
    print("Su pago semanal agregando dias extras es: ", ste)
else:
    print("Su pago semanal es:", ps)
print("Fin del programa")