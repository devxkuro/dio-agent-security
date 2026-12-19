"""
app_corrigido.py — Mesma aplicação de laboratório, após a correção
sugerida pelo DIO Agent: consulta parametrizada (prepared statement),
eliminando o SQL Injection.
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

    # --- CORREÇÃO --------------------------------------------------------
    # A consulta usa placeholders ("?") e passa os valores digitados como
    # parâmetros separados. O driver do banco trata esses valores sempre
    # como dado, nunca como parte da sintaxe SQL — isso elimina a
    # possibilidade de SQL Injection por esse campo.
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cur.execute(query, (usuario, senha))
    # ---------------------------------------------------------------------

    resultado = cur.fetchone()
    conn.close()

    if resultado:
        return {"status": "autenticado", "usuario": resultado[1]}, 200
    return {"status": "falha de autenticação"}, 401


if __name__ == "__main__":
    setup_database()
    app.run(debug=True, host="127.0.0.1", port=5000)
