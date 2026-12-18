import unittest
from missao import Missao, executar, planejar, TOOLS

class Testes(unittest.TestCase):
    def setUp(self):
        self.estado = {"estado":"OK","teste":"PASS"}
    def run_m(self, plano=planejar, limite=3, ferramentas=TOOLS):
        m = Missao("TESTE", limite)
        return executar(m, plano, self.estado, ferramentas), m
    def test_pass(self):
        status,m = self.run_m()
        self.assertEqual(status,"PASS")
        self.assertEqual([x["evento"] for x in m.journal],["INICIO","TOOL","TOOL","FIM"])
    def test_tool_ok_teste_fail(self):
        self.estado["teste"]="FAIL"
        self.assertEqual(self.run_m()[0],"EVIDENCIA_INSUFICIENTE")
    def test_sem_prova(self): self.assertEqual(self.run_m(lambda _: "concluir")[0],"EVIDENCIA_INSUFICIENTE")
    def test_acao_proibida(self): self.assertEqual(self.run_m(lambda _: "gravar")[0],"BLOQUEADO")
    def test_repeticao(self): self.assertEqual(self.run_m(lambda _: "ler")[0],"BLOQUEADO")
    def test_limite(self): self.assertEqual(self.run_m(limite=2)[0],"LIMITE")
    def test_erro(self):
        def quebrar(_): raise TimeoutError("simulado")
        self.assertEqual(self.run_m(ferramentas={"ler":quebrar})[0],"ERRO")
    def test_reexecucao(self):
        _,m = self.run_m()
        n=len(m.journal)
        self.assertEqual(executar(m,planejar,self.estado,TOOLS),"JA_EXECUTADA")
        self.assertEqual(len(m.journal),n)
if __name__ == "__main__": unittest.main()
