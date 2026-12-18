import sqlite3
import unittest

from app import procurar_usuario


class ProcurarUsuarioTest(unittest.TestCase):
    def setUp(self):
        self.database = sqlite3.connect(":memory:")
        self.addCleanup(self.database.close)
        self.database.execute(
            "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT UNIQUE)"
        )
        self.database.executemany(
            "INSERT INTO usuarios VALUES (?, ?)", [(1, "Ana"), (2, "D'Ávila")]
        )

    def test_localiza_nome_exato(self):
        self.assertEqual(procurar_usuario(self.database, "Ana"), 1)

    def test_trata_apostrofo_como_dado(self):
        self.assertEqual(procurar_usuario(self.database, "D'Ávila"), 2)

    def test_nome_desconhecido(self):
        self.assertIsNone(procurar_usuario(self.database, "Desconhecido"))
