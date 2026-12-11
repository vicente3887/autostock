from api import buscar_produtos

produtos = buscar_produtos()

for produto in produtos[:6]:
    print (produto["title"], "-", produto["stock"])