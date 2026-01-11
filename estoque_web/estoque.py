import pandas as pd
import os
from datetime import datetime, date

ARQUIVO_ESTOQUE = "dados/estoque.xlsx"


# =========================
# BASE
# =========================

def criar_arquivo_se_nao_existir():
    if not os.path.exists("dados"):
        os.makedirs("dados")

    if not os.path.exists(ARQUIVO_ESTOQUE):
        df = pd.DataFrame(columns=[
            "codigo",
            "nome",
            "categoria",
            "preco",
            "lote",
            "validade",
            "quantidade"
        ])
        df.to_excel(ARQUIVO_ESTOQUE, index=False)


def ler_estoque():
    criar_arquivo_se_nao_existir()
    return pd.read_excel(ARQUIVO_ESTOQUE)


def salvar_estoque(df):
    df.to_excel(ARQUIVO_ESTOQUE, index=False)


# =========================
# CADASTRO DE PRODUTO
# =========================

def cadastrar_produto(codigo, nome, categoria, preco, lote, validade, quantidade):
    df = ler_estoque()

    # Produto já existe?
    if str(codigo) in df["codigo"].astype(str).values:
        return False

    novo_lote = {
        "codigo": codigo,
        "nome": nome,
        "categoria": categoria,
        "preco": preco,
        "lote": lote,
        "validade": validade,
        "quantidade": quantidade
    }

    df = pd.concat([df, pd.DataFrame([novo_lote])], ignore_index=True)
    salvar_estoque(df)
    return True


# =========================
# ENTRADA DE ESTOQUE (NOVO LOTE)
# =========================

def entrada_estoque(codigo, lote, validade, quantidade):
    df = ler_estoque()

    produto = df[df["codigo"].astype(str) == str(codigo)]
    if produto.empty:
        return False, "Produto não encontrado"

    # Verifica se lote já existe
    if ((produto["lote"] == lote)).any():
        return False, "Lote já existente"

    nome = produto.iloc[0]["nome"]
    categoria = produto.iloc[0]["categoria"]
    preco = produto.iloc[0]["preco"]

    novo_lote = {
        "codigo": codigo,
        "nome": nome,
        "categoria": categoria,
        "preco": preco,
        "lote": lote,
        "validade": validade,
        "quantidade": quantidade
    }

    df = pd.concat([df, pd.DataFrame([novo_lote])], ignore_index=True)
    salvar_estoque(df)
    return True, "Entrada registrada"


# =========================
# SAÍDA DE ESTOQUE (POR LOTE)
# =========================

def saida_estoque(codigo, lote, quantidade):
    df = ler_estoque()

    filtro = (
        (df["codigo"].astype(str) == str(codigo)) &
        (df["lote"] == lote)
    )

    if not filtro.any():
        return False, "Lote não encontrado"

    indice = df[filtro].index[0]

    if df.loc[indice, "quantidade"] < quantidade:
        return False, "Quantidade insuficiente"

    df.loc[indice, "quantidade"] -= quantidade

    # Remove lote se zerar
    if df.loc[indice, "quantidade"] <= 0:
        df = df.drop(indice)

    salvar_estoque(df)
    return True, "Saída registrada"


# =========================
# CONSULTAS
# =========================

def listar_produtos_consolidados():
    df = ler_estoque()
    if df.empty:
        return df

    return df.groupby("codigo").agg({
        "nome": "first",
        "categoria": "first",
        "quantidade": "sum"
    }).reset_index()


def listar_lotes_do_produto(codigo):
    df = ler_estoque()
    return df[df["codigo"].astype(str) == str(codigo)]


def produtos_com_estoque_baixo(limite=10):
    produtos = listar_produtos_consolidados()
    return produtos[produtos["quantidade"] < limite]


def valor_total_estoque():
    df = ler_estoque()
    if df.empty:
        return 0.0

    return float((df["quantidade"] * df["preco"]).sum())

# =========================
# ESTOQUE AGRUPADO + ALERTA DE VALIDADE
# =========================

def dias_para_vencer(data_validade):
    # Se já for datetime/timestamp, converte para date
    if isinstance(data_validade, pd.Timestamp):
        validade = data_validade.date()
    elif isinstance(data_validade, datetime):
        validade = data_validade.date()
    else:
        # assume string no formato brasileiro
        validade = datetime.strptime(data_validade, "%d/%m/%Y").date()
    
    return (validade - date.today()).days



def ler_estoque_agrupado():
    df = ler_estoque()
    produtos = {}

    for _, row in df.iterrows():
        codigo = row["codigo"]

        # cria o produto se ainda não existir
        if codigo not in produtos:
            produtos[codigo] = {
                "codigo": codigo,
                "nome": row["nome"],
                "categoria": row["categoria"],
                "preco": float(row["preco"]),
                "total": 0,
                "lotes": [],
                "tem_alerta": False,
                "tem_vencimento": False

            }

        # --- cálculo de dias para vencer ---
        vence_em = dias_para_vencer(row["validade"])

        # --- status geral do produto (ALERTA NO CARD) ---
        if vence_em < 0:
            produtos[codigo]["tem_vencido"] = True
        elif vence_em < 10:
            produtos[codigo]["tem_alerta"] = True

        # --- formatação da validade ---
        validade_raw = row["validade"]
        if isinstance(validade_raw, (pd.Timestamp, datetime, date)):
            validade_exibicao = validade_raw.strftime("%d/%m/%Y")
        else:
            validade_exibicao = datetime.strptime(
                str(validade_raw).split(" ")[0], "%Y-%m-%d"
            ).strftime("%d/%m/%Y")

        # --- adiciona o lote corretamente ---
        produtos[codigo]["lotes"].append({
            "lote": row["lote"],
            "validade": validade_exibicao,
            "quantidade": int(row["quantidade"]),
            "vence_em": vence_em
        })

        # soma total
        produtos[codigo]["total"] += int(row["quantidade"])

    return list(produtos.values())

    #----- Saida de produtos

def saida_multiplos_lotes(codigo, saidas):
    """
    saidas = [
        {"lote": "L001", "quantidade": 3},
        {"lote": "L002", "quantidade": 2}
    ]
    """
    df = ler_estoque()

    for item in saidas:
        lote = item["lote"]
        quantidade = item["quantidade"]

        filtro = (
            (df["codigo"].astype(str) == str(codigo)) &
            (df["lote"] == lote)
        )

        if not filtro.any():
            return False, f"Lote {lote} não encontrado"

        idx = df[filtro].index[0]

        if df.loc[idx, "quantidade"] < quantidade:
            return False, f"Quantidade insuficiente no lote {lote}"

        df.loc[idx, "quantidade"] -= quantidade

        if df.loc[idx, "quantidade"] <= 0:
            df = df.drop(idx)

    salvar_estoque(df)
    return True, "Venda registrada com sucesso"
