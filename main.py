from api import buscar_produtos
from database import *

produtos = buscar_produtos()

conexao = conectar_banco()
criar_tabela_produtos(conexao)
inserir_produtos(conexao, produtos)
produtos_do_banco = listar_produtos(conexao)
print(f"Total no bd: {len(produtos_do_banco)}")

for p in produtos_do_banco[:5]:
    print(p)