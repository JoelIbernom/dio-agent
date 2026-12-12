import sqlite3

def login_seguro(usuario, senha):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    # CORREÇÃO: Uso de consulta parametrizada (Prepared Statement) com placeholders (?)
    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
    cursor.execute(query, (usuario, senha))

    resultado = cursor.fetchone()
    conn.close()

    if resultado:
        return "Acesso permitido!"
    return "Usuário ou senha inválidos."

if __name__ == "__main__":
    print(login_seguro("admin' --", "qualquer_coisa"))  
