#Crea una lista llamada animales con los valores: "perro", "gato", "pájaro".
#-Imprime el primer y último elemento.
#-Modifica el segundo elemento a "pez" y muestra la lista completa.
animales = ['perro', 'gato', 'pajaro']

print(animales[0])
print(animales[2])
animales.pop(1)
animales.insert(1, 'pez')
print(animales)
