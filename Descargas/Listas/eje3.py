# Dada letras = ["a", "b", "c", "d", "e"]:
# -Extrae los elementos desde el índice 1 al 3 (inclusive).
# -Imprime los primeros 3 elementos.
letras = ['a', 'b', 'c', 'd', 'e']
letras_extraidas = []

letras.remove('a')
letras.remove('b')
letras.remove('c')


letras_extraidas.append("a")
letras_extraidas.append("c")
letras_extraidas.append("b")

print(letras_extraidas)
print(letras)
