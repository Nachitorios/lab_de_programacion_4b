numero1 = int(input('Ingrese Numero: '))
numero2 = int(input('Ingrese otro numero: '))
numero3 = int(input('Ingrese otro numero: '))


if numero1 > numero2 and numero1 > numero3:
    print('Es mayor el numero:', numero1)
elif numero2 > numero1 and numero2 > numero3 :
    print ('Es mayor el numero:', numero2)
else: 
    print('Es mayor el numero:', numero3)

# Solicitar tres números y mostrar cuál es el mayor.