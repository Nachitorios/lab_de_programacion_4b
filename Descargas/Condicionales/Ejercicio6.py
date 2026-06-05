anio = int(input('Ingrese año: '))

if anio % 4 == 0 and anio % 100 != 0 or anio % 366 == 0:
    print('Usted nacio en año bisiesto')

else:
    print('Usted nacio en año habitual')