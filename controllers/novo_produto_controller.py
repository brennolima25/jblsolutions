from flask import Blueprint, render_template, request
from cnn import ConexaoBD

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

        conexao = ConexaoBD().conectar()
        if conexao:
            cursor = conexao.cursor()
            sql = """
                INSERT INTO produtos (
                    codigo, nome, categoria, quantidade_atual,
                    estoque_minimo, valor_unitario, unidade, observacoes
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            valores = (
                codigo,
                nome,
                categoria,
                quantidade_atual,
                estoque_minimo,
                valor_unitario,
                unidade,
                observacoes,
            )
            cursor.execute(sql, valores)
            conexao.commit()
            cursor.close()
            conexao.close()
            salvo = True

    return render_template("novo_produto.html", salvo=salvo)