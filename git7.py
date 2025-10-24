cantidadDePersonas=int(input("para cuantas personas es el banquete: "))
costoDeLangosta=95.00
personas200o300=85.00
personas300omas=75.00
if cantidadDePersonas<200:
    print(f"el costo sera de {costoDeLangosta} y el total sera de {costoDeLangosta*cantidadDePersonas}")
elif 200<=cantidadDePersonas<=300:
    print(f"el costo sera de {personas200o300} y el total sera de {cantidadDePersonas*personas200o300}")
elif cantidadDePersonas>300:
    print(f"el costo sera de {personas300omas} y el total sera de {cantidadDePersonas*personas300omas}")
else:
    print("a digitado mas vuelva y intente")