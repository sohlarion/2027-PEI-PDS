
from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "chave-local-de-desenvolvimento")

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

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL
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

    busca = request.args.get("busca", "").strip()

    conexao = conectar_banco()
    cursor = conexao.cursor()

    if busca:
        cursor.execute(
            """
            SELECT * FROM livros
            WHERE titulo LIKE ? OR autor LIKE ?
            ORDER BY titulo
            """,
            (f"%{busca}%", f"%{busca}%")
        )
    else:
        cursor.execute("SELECT * FROM livros ORDER BY titulo")

    livros = cursor.fetchall()
    conexao.close()

    return render_template(
        "index.html",
        livros=livros,
        busca=busca
    )


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip()
        senha = request.form.get("senha", "")

        if len(nome) < 3 or len(senha) < 8 or not email:
            flash("Preencha os campos corretamente.")
            return redirect(url_for("cadastro"))

        senha_protegida = generate_password_hash(senha)

        conexao = conectar_banco()
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO usuarios (nome, email, senha)
                VALUES (?, ?, ?)
                """,
                (nome, email, senha_protegida)
            )

            conexao.commit()
            flash("Conta criada com sucesso!")

        except sqlite3.IntegrityError:
            flash("Esse nome de usuário ou e-mail já está cadastrado.")

        finally:
            conexao.close()

        return redirect(url_for("cadastro"))

    return render_template("cadastro.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        senha = request.form.get("senha", "")

        conexao = conectar_banco()
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT id, nome, senha FROM usuarios WHERE email = ?",
            (email,)
        )

        usuario = cursor.fetchone()
        conexao.close()

        if usuario and check_password_hash(usuario[2], senha):
            session.clear()
            session["usuario_id"] = usuario[0]
            session["usuario_nome"] = usuario[1]

            flash("Login realizado com sucesso!")
            return redirect(url_for("inicio"))

        flash("E-mail ou senha incorretos.")
        return redirect(url_for("login"))

    return render_template("login.html")


@app.route("/sair")
def sair():
    session.clear()
    flash("Você saiu da sua conta.")
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    criar_tabela()
    app.run(debug=True)