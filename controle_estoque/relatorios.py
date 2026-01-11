import pandas as pd
from estoque import ler_estoque


def mostrar_estoque():
    df = ler_estoque()

    if df.empty:
        print("Estoque vazio.")
        return

    print("\nESTOQUE ATUAL:")
    print(df)


def produtos_com_estoque_baixo(limite=10):
    df = ler_estoque()
    baixos = df[df["quantidade"] <= limite]

    if baixos.empty:
        print("Nenhum produto com estoque baixo.")
    else:
        print(f"\nProdutos com estoque baixo (≤ {limite} unidades):")
        print(baixos[["codigo", "nome", "quantidade"]])

def valor_total_estoque():
    df = ler_estoque()
    df["valor_total"] = df["quantidade"] * df["preco"]

    total = df["valor_total"].sum()
    print(f"\nValor total em estoque: R$ {total:.2f}")
