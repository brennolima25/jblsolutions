from flask import Blueprint, render_template, request, redirect, url_for
from dados_temp import produtos_temp

produtos_bp = Blueprint("produtos", __name__)


def calcular_status(qtd, minimo):
    if qtd <= 0:
        return "critico", "Crítico"
    if qtd < minimo:
        return "baixo", "Estoque Baixo"
    return "normal", "Normal"


@produtos_bp.route("/produtos")
def produtos():
    lista_formatada = []
    for p in produtos_temp:
        status_slug, status_label = calcular_status(p["quantidade_atual"], p["estoque_minimo"])
        item = dict(p)
        item["status_slug"] = status_slug
        item["status_label"] = status_label
        lista_formatada.append(item)

    return render_template("produtos.html", produtos=lista_formatada)


@produtos_bp.route("/produtos/editar/<int:produto_id>", methods=["POST"])
def editar_produto(produto_id):
    for p in produtos_temp:
        if p["id"] == produto_id:
            p["codigo"] = request.form.get("codigo", p["codigo"]).strip()
            p["nome"] = request.form.get("nome", p["nome"]).strip()
            p["categoria"] = request.form.get("categoria", p["categoria"]).strip()
            p["quantidade_atual"] = int(request.form.get("quantidade_atual", p["quantidade_atual"]) or 0)
            p["estoque_minimo"] = int(request.form.get("estoque_minimo", p["estoque_minimo"]) or 0)
            p["valor_unitario"] = float(request.form.get("valor_unitario", p["valor_unitario"]) or 0)
            break
    return redirect(url_for("produtos.produtos"))


@produtos_bp.route("/produtos/excluir/<int:produto_id>", methods=["POST"])
def excluir_produto(produto_id):
    global produtos_temp
    produtos_temp[:] = [p for p in produtos_temp if p["id"] != produto_id]
    return redirect(url_for("produtos.produtos"))
