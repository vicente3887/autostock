import requests

def buscar_produtos():
    resposta = requests.get("https://dummyjson.com/products")
    resposta.raise_for_status()
    dados = resposta.json()
    return dados["products"]
