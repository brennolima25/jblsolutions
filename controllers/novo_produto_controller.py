from flask import Blueprint, render_template, request, redirect, url_for
from dados_temp import produtos_temp

novo_produto_bp = Blueprint("novo_produto", __name__)


@novo_produto_bp.route("/novo-produto", methods=["GET", "POST"])
def novo_produto():
    salvo = False

    if request.method == "POST":
        codigo = request.form.get("codigo", "").strip()
        categoria = request.form.get("categoria", "").strip()
        nome = request.form.get("nome", "").strip()
        quantidade_atual = int(request.form.get("quantidade_atual", 0) or 0)
        estoque_minimo = int(request.form.get("estoque_minimo", 10) or 10)
        valor_unitario = float(request.form.get("valor_unitario", 0) or 0)
        unidade = request.form.get("unidade", "un").strip()
        observacoes = request.form.get("observacoes", "").strip()

        novo_id = max([p["id"] for p in produtos_temp], default=0) + 1

        produtos_temp.append({
            "id": novo_id,
            "codigo": codigo,
            "nome": nome,
            "categoria": categoria,
            "quantidade_atual": quantidade_atual,
            "estoque_minimo": estoque_minimo,
            "valor_unitario": valor_unitario,
            "unidade": unidade,
            "observacoes": observacoes,
        })
        salvo = True
        return redirect(url_for("produtos.produtos"))

    return render_template("novo_produto.html", salvo=salvo)
