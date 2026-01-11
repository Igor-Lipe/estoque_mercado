import pandas as pd
from datetime import datetime
import os

ARQUIVO_ESTOQUE = "estoque.xlsx"


def criar_arquivo_se_nao_existir():
    if not os.path.exists(ARQUIVO_ESTOQUE):
        df = pd.DataFrame(columns=[
            "codigo",
            "nome",
            "categoria",
            "quantidade",
            "preco"
        ])
        df.to_excel(ARQUIVO_ESTOQUE, index=False)


def ler_estoque():
    criar_arquivo_se_nao_existir()
    df = pd.read_excel(ARQUIVO_ESTOQUE, dtype={"codigo": str})
    return df

def salvar_estoque(df):
    df.to_excel(ARQUIVO_ESTOQUE, index=False)


def cadastrar_produto(codigo, nome, categoria, quantidade, preco):
    codigo = str(codigo)
    df = ler_estoque()

    if codigo in df["codigo"].values:
        print("ERRO: Código de produto já cadastrado!.")
        return

    novo_produto = {
        "codigo": codigo,
        "nome": nome,
        "categoria": categoria,
        "quantidade": quantidade,
        "preco": preco
    }

    df = pd.concat([df, pd.DataFrame([novo_produto])], ignore_index=True)
    salvar_estoque(df)
    print("Produto cadastrado com sucesso.")


def entrada_estoque(codigo, quantidade):
    df = ler_estoque()

    if codigo not in df["codigo"].values:
        print("Produto não encontrado.")
        return

    df.loc[df["codigo"] == codigo, "quantidade"] += quantidade
    salvar_estoque(df)
    print("Entrada de estoque registrada.")


def saida_estoque(codigo, quantidade):
    df = ler_estoque()

    if codigo not in df["codigo"].values:
        print("Produto não encontrado.")
        return

    quantidade_atual = df.loc[df["codigo"] == codigo, "quantidade"].values[0]

    if quantidade > quantidade_atual:
        print("Quantidade insuficiente em estoque.")
        return

    df.loc[df["codigo"] == codigo, "quantidade"] -= quantidade
    salvar_estoque(df)
    print("Saída de estoque registrada.")
