
from flask import Flask, render_template, request, redirect, url_for, flash, session, abort
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "chave-local-de-desenvolvimento")

PASTA_BIBLIOTECA = os.path.join(os.path.dirname(__file__), "biblioteca")
BANCO_DADOS = os.path.join(PASTA_BIBLIOTECA, "biblioteca.db")


def conectar_banco():
    conexao = sqlite3.connect(BANCO_DADOS)
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao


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

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resenhas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            livro_id INTEGER NOT NULL,
            texto TEXT NOT NULL,
            nota INTEGER NOT NULL CHECK(nota BETWEEN 0 AND 10),
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
            FOREIGN KEY (livro_id) REFERENCES livros(id),
            UNIQUE (usuario_id, livro_id)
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

        if not titulo or not autor or not genero or not ano.isdigit():
            flash("Preencha todos os campos corretamente.")
            return redirect(url_for("inicio"))

        conexao = conectar_banco()
        cursor = conexao.cursor()

        cursor.execute("""
            INSERT INTO livros (titulo, autor, genero, ano)
            VALUES (?, ?, ?, ?)
        """, (titulo, autor, genero, int(ano)))

        conexao.commit()
        conexao.close()

        flash("Livro cadastrado com sucesso!")
        return redirect(url_for("inicio"))

    busca = request.args.get("busca", "").strip()

    conexao = conectar_banco()
    cursor = conexao.cursor()

    if busca:
        cursor.execute("""
            SELECT * FROM livros
            WHERE titulo LIKE ? OR autor LIKE ?
            ORDER BY titulo
        """, (f"%{busca}%", f"%{busca}%"))
    else:
        cursor.execute("SELECT * FROM livros ORDER BY titulo")

    livros = cursor.fetchall()
    conexao.close()

    return render_template("index.html", livros=livros, busca=busca)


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
            cursor.execute("""
                INSERT INTO usuarios (nome, email, senha)
                VALUES (?, ?, ?)
            """, (nome, email, senha_protegida))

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

        cursor.execute("""
            SELECT id, nome, senha
            FROM usuarios
            WHERE email = ?
        """, (email,))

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


@app.route("/livro/<int:livro_id>", methods=["GET", "POST"])
def detalhe_livro(livro_id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM livros WHERE id = ?", (livro_id,))
    livro = cursor.fetchone()

    if livro is None:
        conexao.close()
        abort(404)

    if request.method == "POST":
        if not session.get("usuario_id"):
            conexao.close()
            flash("Entre na sua conta para publicar uma resenha.")
            return redirect(url_for("login"))

        texto = request.form.get("texto", "").strip()
        nota = request.form.get("nota", "").strip()

        if not texto or not nota.isdigit() or not 0 <= int(nota) <= 10:
            conexao.close()
            flash("Escreva uma resenha e informe uma nota entre 0 e 10.")
            return redirect(url_for("detalhe_livro", livro_id=livro_id))

        usuario_id = session["usuario_id"]
        nota = int(nota)

        cursor.execute("""
            SELECT id FROM resenhas
            WHERE usuario_id = ? AND livro_id = ?
        """, (usuario_id, livro_id))

        resenha_existente = cursor.fetchone()

        if resenha_existente:
            cursor.execute("""
                UPDATE resenhas
                SET texto = ?, nota = ?
                WHERE id = ?
            """, (texto, nota, resenha_existente[0]))

            flash("Sua resenha foi atualizada com sucesso!")
        else:
            cursor.execute("""
                INSERT INTO resenhas (usuario_id, livro_id, texto, nota)
                VALUES (?, ?, ?, ?)
            """, (usuario_id, livro_id, texto, nota))

            flash("Resenha publicada com sucesso!")

        conexao.commit()
        conexao.close()

        return redirect(url_for("detalhe_livro", livro_id=livro_id))

    cursor.execute("""
        SELECT usuarios.nome, resenhas.texto, resenhas.nota,
               resenhas.usuario_id, resenhas.id
        FROM resenhas
        JOIN usuarios ON usuarios.id = resenhas.usuario_id
        WHERE resenhas.livro_id = ?
        ORDER BY resenhas.id DESC
    """, (livro_id,))

    resenhas = cursor.fetchall()

    cursor.execute("""
        SELECT AVG(nota)
        FROM resenhas
        WHERE livro_id = ?
    """, (livro_id,))

    media = cursor.fetchone()[0]

    conexao.close()

    return render_template(
        "resenha.html",
        livro=livro,
        resenhas=resenhas,
        media=media
    )


@app.route("/excluir-resenha/<int:resenha_id>", methods=["POST"])
def excluir_resenha(resenha_id):
    if not session.get("usuario_id"):
        flash("Entre na sua conta para excluir uma resenha.")
        return redirect(url_for("login"))

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT livro_id
        FROM resenhas
        WHERE id = ? AND usuario_id = ?
    """, (resenha_id, session["usuario_id"]))

    resenha = cursor.fetchone()

    if resenha is None:
        conexao.close()
        flash("Resenha não encontrada ou você não tem permissão para excluí-la.")
        return redirect(url_for("inicio"))

    livro_id = resenha[0]

    cursor.execute("""
        DELETE FROM resenhas
        WHERE id = ? AND usuario_id = ?
    """, (resenha_id, session["usuario_id"]))

    conexao.commit()
    conexao.close()

    flash("Sua resenha foi excluída com sucesso!")
    return redirect(url_for("detalhe_livro", livro_id=livro_id))


if __name__ == "__main__":
    criar_tabela()
    app.run(debug=True)