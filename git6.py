costoTraje=float(input("ingrese el valor del traje: "))
descuentoDel8=costoTraje-0.08
descuentoDel15=costoTraje-0.15
if 2500.00>costoTraje:
    print(f"usted tendra un descuento del 8% por eso le queda en: {descuentoDel8}")
elif 2500.00<costoTraje:
    print(f"usted tendra un descuenti del 15% por eso le queda en: {descuentoDel15}")
else:
    print("gracias por su compra")