import sqlite3


def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not usuario:
        return "Acesso negado."
    if not isinstance(senha, str) or not senha:
        return "Acesso negado."

    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND senha = ? LIMIT 1",
            (usuario, senha),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado:
        return "Acesso permitido!"
    return "Acesso negado."