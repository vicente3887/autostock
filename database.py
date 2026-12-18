import sqlite3
from pathlib import Path

def conectar_banco():
    pasta_data = Path("data")
    pasta_data.mkdir(exist_ok=True)

    caminho_banco = pasta_data / "autostock.db"
    conexao = sqlite3.connect(caminho_banco)

    conexao.execute("PRAGMA foreign_keys = ON")
    
    return conexao

def criar_tabela_produtos(conexao):
    comando_sql = """
    CREATE TABLE IF NOT EXISTS produtos(
    id INTEGER PRIMARY KEY,
    titulo TEXT NOT NULL,
    preco REAL NOT NULL,
    estoque INTEGER NOT NULL
    )"""
    cursor = conexao.cursor()
    cursor.execute(comando_sql)
    conexao.commit()

def criar_tabela_alerta(conexao):
    sql = """CREATE TABLE IF NOT EXISTS alertas(
    id INTEGER NOT NULL,
    id_alerta INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    estoque INTEGER NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (id) REFERENCES produtos(id)
    )"""
    cursor = conexao.cursor()
    cursor.execute(sql)
    conexao.commit()
    
def inserir_produtos(conexao, produtos):
    cursor = conexao.cursor()
    sql = """
    INSERT INTO produtos(id, titulo, preco, estoque)
    VALUES (?, ?, ?, ?)
    ON CONFLICT(id) DO UPDATE SET 
    titulo = excluded.titulo,
    preco = excluded.preco,
    estoque = excluded.estoque"""
    for produto in produtos:
        cursor.execute(sql, (
            produto["id"],
            produto["title"],
            produto["price"],
            produto["stock"]
        ))
    conexao.commit()

def inserir_alertas(conexao, analisar_estoque):
     cursor = conexao.cursor()

     sql = """ INSERT INTO alertas(id, titulo, estoque, status)
     VALUES (?, ?, ?, ?)"""
     for item in analisar_estoque:
          cursor.execute(sql, (item[0], item[1], item[2], item[3]))
     
     conexao.commit()
          

def listar_produtos(conexao):
        cursor = conexao.cursor()
        sql = "SELECT id, titulo, preco, estoque FROM produtos"
        cursor.execute(sql)
        produtos = cursor.fetchall()

        return produtos   
