# Crea una lista de compras con: "pan", "arroz", "atun".
#-Añadir "queso" al final.
#-Elimina "atun".
#-Imprime la lista final y su longitud.
lista_de_compras = ['pan','arroz','atun']

lista_de_compras.append('queso')
lista_de_compras.remove('atun')

print(lista_de_compras)
print(len(lista_de_compras))