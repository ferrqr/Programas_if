#Programa 1
#Maria Fernanda Quintero Ramirez
print("Descuentos segun tu edad para la venta de boletos")
edad=float(input("Ingresa su edad"))
bol=float(input("Ingresa precio del boleto"))
if (edad>=1)and(edad<=12):
    print("Tienes el 50% de descuento en la compra de tu boleto")
    desc1=bol*0.5
    print("El pago final de tu boleto es: ",desc1)
if (edad>=13)and(edad<=17):
    print("Tienes el 30% de descuento en la compra de tu boleto")
    tot2=bol*0.3
    desc2=bol-tot2
    print("El pago final de tu boleto es: ",desc2)
if (edad>=18)and(edad<=59):
    print("Tienes el 20% de descuento en la compra de tu boleto")
    tot3=bol*0.2
    desc3=bol-tot3
    print("El pago final de tu boleto es: ",desc3)
if (edad>=60):
    print("Tienes el boleto gratis")
print("Fin del programa")