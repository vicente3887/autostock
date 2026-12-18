from api import buscar_produtos
from database import *
from automation import *

produtos = buscar_produtos()
conexao = conectar_banco()

criar_tabela_produtos(conexao)
criar_tabela_alerta(conexao)
inserir_produtos(conexao, produtos)

produtos_do_banco = listar_produtos(conexao)
print(f"Total no bd: {len(produtos_do_banco)}")

lista = analisar_estoque(conexao)
for p in lista:
    print(p)
