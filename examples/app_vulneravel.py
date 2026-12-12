import sqlite3

def login_inseguro(usuario, senha):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    # VULNERABILIDADE: Concatenação direta da entrada do usuário na query SQL (SQL Injection)
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
    print(f"[DEBUG] Executando query: {query}")

    cursor.execute(query)
    resultado = cursor.fetchone()
    conn.close()

    if resultado:
        return "Acesso permitido!"
    return "Usuário ou senha inválidos."

if __name__ == "__main__":
    print(login_inseguro("admin' --", "qualquer_coisa"))
