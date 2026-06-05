#  Dada frutas = ["manzana", "banana", "naranja", "uva"]:
# -Para encontrar la posición de "banana".
# -Reemplaza "uva" por "sandía" usando su índice.
frutas = ['manzana','banana','naranja','uva']
print(frutas.index('uva'))
frutas.insert(3, 'Sandia')
print(frutas)
frutas.remove('uva')
print(frutas)