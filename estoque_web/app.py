from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

from estoque import (
    cadastrar_produto,
    ler_estoque_agrupado,
    valor_total_estoque,
    entrada_estoque,
    saida_multiplos_lotes
)

app = Flask(__name__)
app.secret_key = "estoque123"


# ================= CONTEXT PROCESSOR =================
@app.context_processor
def inject_valor_estoque():
    return {
        "total_estoque": valor_total_estoque()
    }


# ================= ROTAS =================

@app.route("/")
def index():
    return render_template("index.html")


# -------- Cadastro de produto --------
@app.route("/cadastrar", methods=["GET", "POST"])
def cadastrar():

    if request.method == "POST":
        codigo = request.form["codigo"]
        nome = request.form["nome"]
        categoria = request.form["categoria"]
        preco = float(request.form["preco"].replace(",", "."))
        lote = request.form["lote"]

        try:
            validade = datetime.strptime(request.form["validade"], "%Y-%m-%d")
        except ValueError:
            flash("Data inválida.", "erro")
            return redirect(url_for("cadastrar"))

        quantidade = int(request.form["quantidade"])

        sucesso = cadastrar_produto(
            codigo, nome, categoria, preco, lote, validade, quantidade
        )

        if sucesso:
            flash("Produto cadastrado com sucesso!", "sucesso")
            return redirect(url_for("estoque"))
        else:
            flash("Código de produto já existente.", "erro")

    return render_template("cadastrar.html")


# -------- Estoque --------
@app.route("/estoque")
def estoque():
    produtos = ler_estoque_agrupado()
    return render_template("estoque.html", produtos=produtos)


# -------- Produto / Lotes --------
@app.route("/produto/<codigo>")
def produto(codigo):

    produtos = ler_estoque_agrupado()
    produto = next(
        (p for p in produtos if str(p["codigo"]) == str(codigo)),
        None
    )

    if not produto:
        flash("Produto não encontrado.", "erro")
        return redirect(url_for("estoque"))

    return render_template("produto.html", produto=produto)


# -------- Entrada de novo lote --------
@app.route("/produto/<codigo>/novo-lote", methods=["GET", "POST"])
def novo_lote(codigo):

    produtos = ler_estoque_agrupado()
    produto = next(
        (p for p in produtos if str(p["codigo"]) == str(codigo)),
        None
    )

    if not produto:
        flash("Produto não encontrado.", "erro")
        return redirect(url_for("estoque"))

    if request.method == "POST":
        lote = request.form["lote"]

        try:
            validade = datetime.strptime(request.form["validade"], "%Y-%m-%d")
        except ValueError:
            flash("Data inválida.", "erro")
            return redirect(url_for("novo_lote", codigo=codigo))

        quantidade = int(request.form["quantidade"])

        sucesso, msg = entrada_estoque(
            codigo=codigo,
            lote=lote,
            validade=validade,
            quantidade=quantidade
        )

        flash(msg, "sucesso" if sucesso else "erro")

        if sucesso:
            return redirect(url_for("produto", codigo=codigo))

    return render_template("novo_lote.html", produto=produto)


# -------- Venda / Saída (múltiplos lotes) --------
@app.route("/produto/<codigo>/venda", methods=["POST"])
def venda(codigo):

    produtos = ler_estoque_agrupado()
    produto = next(
        (p for p in produtos if str(p["codigo"]) == str(codigo)),
        None
    )

    if not produto:
        flash("Produto não encontrado.", "erro")
        return redirect(url_for("estoque"))

    saidas = []

    for lote in produto["lotes"]:
        campo = f"quantidade_{lote['lote']}"
        valor = request.form.get(campo)

        # campo vazio → ignora
        if not valor:
            continue

        qtd = int(valor)

        if qtd <= 0:
            continue

        if qtd > lote["quantidade"]:
            flash(
                f"Lote {lote['lote']} possui apenas {lote['quantidade']} unidades.",
                "erro"
            )
            return redirect(url_for("produto", codigo=codigo))

        saidas.append({
            "lote": lote["lote"],
            "quantidade": qtd
        })

    if not saidas:
        flash("Nenhuma quantidade informada.", "erro")
        return redirect(url_for("produto", codigo=codigo))

    sucesso, msg = saida_multiplos_lotes(codigo, saidas)
    flash(msg, "sucesso" if sucesso else "erro")

    return redirect(url_for("produto", codigo=codigo))


# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)
