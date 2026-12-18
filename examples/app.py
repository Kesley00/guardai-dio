"""Exemplo defensivo de consulta parametrizada ao SQLite."""

import sqlite3


def procurar_usuario(connection: sqlite3.Connection, nome: str) -> int | None:
    """Retorna o identificador para uma correspondência exata de nome."""
    row = connection.execute(
        "SELECT id FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()
    return row[0] if row else None
