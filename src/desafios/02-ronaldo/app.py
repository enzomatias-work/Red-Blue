import os
import sqlite3
from flask import Flask, request, render_template_string

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "RBLAB{teste}")
DB = "/tmp/users.db"

def init_db():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS users")
    con.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)")
    con.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'Zx9!kP2#qLm7', 'admin')")
    con.execute("INSERT INTO users (username, password, role) VALUES ('guest', 'guest', 'user')")
    con.commit()
    con.close()

PAGE = """
<!DOCTYPE html>
<html lang="pt"><head><meta charset="utf-8"><title>Portal do Balneário</title></head>
<body>
  <h1>Portal do Balneário</h1>
  <p>Consulta o horário do balneário. Acesso reservado aos jogadores e à equipa técnica.</p>
  <form method="post" action="/login">
    <p>Utilizador: <input name="username"></p>
    <p>Palavra-passe: <input name="password" type="password"></p>
    <button type="submit">Entrar</button>
  </form>
  <p>{{ msg }}</p>
</body></html>
"""

@app.route("/")
def index():
    return render_template_string(PAGE, msg="")

@app.route("/login", methods=["POST"])
def login():
    u = request.form.get("username", "")
    p = request.form.get("password", "")
    # FALHA PROPOSITADA: a consulta junta o input sem o proteger
    query = f"SELECT username, role FROM users WHERE username = '{u}' AND password = '{p}'"
    try:
        con = sqlite3.connect(DB)
        row = con.execute(query).fetchone()
        con.close()
    except Exception:
        return render_template_string(PAGE, msg="Erro na consulta."), 500
    if row and row[1] == "admin":
        return render_template_string(PAGE, msg="Bem-vindo, treinador! " + FLAG)
    if row:
        return render_template_string(PAGE, msg="Bem-vindo, " + row[0] + ". Sem acesso à área reservada.")
    return render_template_string(PAGE, msg="Credenciais inválidas.")

init_db()
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
