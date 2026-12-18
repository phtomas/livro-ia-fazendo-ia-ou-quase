import unittest
from bancada import cadeia, python_direto, parser

class TesteBancada(unittest.TestCase):
    def comparar(self, leituras, estado):
        r = {"id": "BAN-01", "leituras": leituras}
        result = cadeia.invoke(r)
        self.assertEqual(result.estado, estado)
        self.assertEqual(result, python_direto(r))
        self.assertEqual(len(result.evidencia), 64)
    def test_normal(self): self.comparar([1, 79], "OK")
    def test_limiar(self): self.comparar([79, 80], "REVISAR")
    def test_vazio(self): self.comparar([], "SEM_DADOS")
    def test_invalido(self):
        for fn in [cadeia.invoke, python_direto]:
            with self.assertRaises(ValueError):
                fn({"id": "BAN-01", "leituras": [True]})
    def test_hash_independente(self):
        a, b = cadeia.batch([{"id":"A", "leituras":[1]}, {"id":"B", "leituras":[1]}])
        self.assertNotEqual(a.evidencia, b.evidencia)
    def test_parser_rejeita(self):
        from langchain_core.exceptions import OutputParserException
        with self.assertRaises(OutputParserException):
            parser.invoke('{"estado":"INVENTADO","evidencia":"x"}')
if __name__ == "__main__": unittest.main()
