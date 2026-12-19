"""
app.py — Aplicação de laboratório INTENCIONALMENTE vulnerável.

Objetivo: servir como alvo de estudo para o DIO Agent (skill de análise
de vulnerabilidades). Não use este código fora de um ambiente de
laboratório isolado e nunca em produção.

Vulnerabilidade proposital: a consulta SQL é montada por concatenação
de strings com o que a pessoa digitou no formulário de login, permitindo
SQL Injection (ex.: usuário = admin' -- ).
"""

import sqlite3
from flask import Flask, request

app = Flask(__name__)
DB_PATH = "lab.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def setup_database():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY,
            usuario TEXT NOT NULL,
            senha TEXT NOT NULL
        )
        """
    )
    cur.execute("SELECT COUNT(*) FROM usuarios")
    if cur.fetchone()[0] == 0:
        cur.execute(
            "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
            ("admin", "senha_super_secreta"),
        )
    conn.commit()
    conn.close()


@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("usuario", "")
    senha = request.form.get("senha", "")

    conn = get_connection()
    cur = conn.cursor()

    # --- TRECHO VULNERÁVEL ---------------------------------------------
    # A consulta é montada concatenando diretamente a entrada do usuário,
    # sem nenhuma sanitização ou uso de parâmetros. Isso permite que uma
    # pessoa manipule a lógica da consulta SQL inserindo caracteres de
    # controle da linguagem SQL (ex.: aspas simples, "--", "OR 1=1").
    query = (
        "SELECT * FROM usuarios WHERE usuario = '"
        + usuario
        + "' AND senha = '"
        + senha
        + "'"
    )
    # ---------------------------------------------------------------------

    cur.execute(query)
    resultado = cur.fetchone()
    conn.close()

    if resultado:
        return {"status": "autenticado", "usuario": resultado[1]}, 200
    return {"status": "falha de autenticação"}, 401


if __name__ == "__main__":
    setup_database()
    app.run(debug=True, host="127.0.0.1", port=5000)
