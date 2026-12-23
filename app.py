
from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

# Localização do banco de dados
PASTA_BIBLIOTECA = os.path.join(os.path.dirname(__file__), "biblioteca")
BANCO_DADOS = os.path.join(PASTA_BIBLIOTECA, "biblioteca.db")


def conectar_banco():
    return sqlite3.connect(BANCO_DADOS)


def criar_tabela():
    os.makedirs(PASTA_BIBLIOTECA, exist_ok=True)

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            genero TEXT NOT NULL,
            ano INTEGER NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()


@app.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        titulo = request.form.get("titulo", "").strip()
        autor = request.form.get("autor", "").strip()
        genero = request.form.get("genero", "").strip()
        ano = request.form.get("ano", "").strip()

        if titulo and autor and genero and ano.isdigit():
            conexao = conectar_banco()
            cursor = conexao.cursor()

            cursor.execute(
                """
                INSERT INTO livros (titulo, autor, genero, ano)
                VALUES (?, ?, ?, ?)
                """,
                (titulo, autor, genero, int(ano))
            )

            conexao.commit()
            conexao.close()

        return redirect(url_for("inicio"))

    # Recebe o texto digitado na pesquisa
    busca = request.args.get("busca", "").strip()

    conexao = conectar_banco()
    cursor = conexao.cursor()

    if busca:
        # Pesquisa pelo título ou pelo autor
        cursor.execute(
            """
            SELECT * FROM livros
            WHERE titulo LIKE ? OR autor LIKE ?
            ORDER BY titulo
            """,
            (f"%{busca}%", f"%{busca}%")
        )
    else:
        # Mostra todos os livros quando não há pesquisa
        cursor.execute("SELECT * FROM livros ORDER BY titulo")

    livros = cursor.fetchall()
    conexao.close()

    return render_template(
        "index.html",
        livros=livros,
        busca=busca
    )


if __name__ == "__main__":
    criar_tabela()
    app.run(debug=True)