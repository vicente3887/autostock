from database import listar_produtos

def classificar_estoque(quantidade):
    if quantidade <= 5:
        return "Crítico"
    elif quantidade < 16:
        return "Baixo"
    else:
        return "Normal"

def analisar_estoque(conexao):
    produtos = listar_produtos(conexao)
    produtos_atencao = []

    for p in produtos:
        quantidade = p[3]
        status = classificar_estoque(quantidade)
        if status != "Normal":
            produtos_atencao.append((p[0], p[1], quantidade, status))
    return produtos_atencao