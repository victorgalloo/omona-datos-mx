import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
from urllib.error import HTTPError

import dof

FECHA = "2026-12-10"


class IndiceTest(unittest.TestCase):
    def salida(self, filas, total):
        datos = {"filtros": {"fecha": FECHA}, "filas": filas, "total": total}
        with redirect_stdout(io.StringIO()) as out:
            dof.resumen(datos, FECHA)
        return out.getvalue()

    def test_parcial(self):
        texto = self.salida([{"fecha": FECHA}, {"fecha": FECHA, "titulo": None}], 3)
        self.assertIn("2 de 3 (parcial)", texto)
        self.assertIn("Sin título en esta página: 2", texto)
        self.assertIn("corte: sin dato", texto)

    def test_vacio(self):
        self.assertIn("Sin coincidencias", self.salida([], 0))

    def test_incompleto_no_es_vacio(self):
        for filas, total in [(None, 0), ([], None), ([], 1), ([{}], 1)]:
            with self.subTest(filas=filas, total=total), self.assertRaises(ValueError):
                self.salida(filas, total)

    @patch("dof.consultar")
    def test_limite_local(self, consulta):
        for limite in ("0", "101"):
            with patch("sys.argv", ["dof.py", FECHA, "--limite", limite]), \
                    patch("sys.stderr", io.StringIO()), self.assertRaises(SystemExit):
                dof.main()
        consulta.assert_not_called()

    @patch("sys.argv", ["dof.py", FECHA])
    @patch("dof.consultar", side_effect=HTTPError(dof.BASE, 429, "", {}, None))
    def test_sin_reintentos(self, consulta):
        with self.assertRaisesRegex(SystemExit, "429"):
            dof.main()
        consulta.assert_called_once()
