import sqlite3
from pathlib import Path

def conectar_banco():
    pasta_data = Path("data")
    pasta_data.mkdir(exist_ok=True)

    caminho_banco = pasta_data / "autostock.db"
    conexao = sqlite3.connect(caminho_banco)
    print(conexao)
    return conexao

conectar_banco()