# 6) Encontrar el número máximo en una lista de números.
# por el usuario.
lista_numeros = [30,50,8,40]
numero_maximo = 0

for i in lista_numeros:
    if i > numero_maximo:
        numero_maximo = i

print('El numero maximo es:', numero_maximo)