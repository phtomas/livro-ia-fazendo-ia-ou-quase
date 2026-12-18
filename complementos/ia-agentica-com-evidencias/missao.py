"""Controlador de missões simulado. Sem acesso a dispositivos ou rede."""
from dataclasses import dataclass, field
from typing import Callable

@dataclass
class Missao:
    id: str
    limite: int = 3
    journal: list[dict] = field(default_factory=list)

    def log(self, evento, **dados):
        self.journal.append({"passo": len(self.journal)+1, "evento": evento, **dados})

def executar(m: Missao, decidir: Callable, estado: dict, ferramentas: dict):
    """decidir observa estado e retorna uma ação; controlador é autoridade."""
    if m.journal:  # este objeto de missão jamais é executado duas vezes
        return "JA_EXECUTADA"
    provas = {}
    m.log("INICIO", missao=m.id, limite=m.limite)
    for _ in range(max(0, m.limite)):
        acao = decidir(dict(provas))
        if acao == "concluir":
            ok = (provas.get("ler") == {"estado": "OK"} and
                  provas.get("validar") == {"teste": "PASS"})
            status = "PASS" if ok else "EVIDENCIA_INSUFICIENTE"
            m.log("FIM", status=status)
            return status
        # Permissão separada da escolha do planejador; leitura e validação apenas.
        if acao not in {"ler", "validar"} or acao not in ferramentas:
            m.log("BLOQUEIO", acao=str(acao))
            return "BLOQUEADO"
        if acao in provas:
            m.log("BLOQUEIO_REPETICAO", acao=acao)
            return "BLOQUEADO"
        try:
            r = ferramentas[acao](estado.copy())
        except Exception as exc:
            m.log("ERRO", acao=acao, tipo=type(exc).__name__)
            return "ERRO"
        provas[acao] = r
        m.log("TOOL", acao=acao, resultado=r)
    m.log("FIM", status="LIMITE")
    return "LIMITE"

def planejar(provas):
    """Substituto determinístico do planejador; escolhe segundo observações."""
    if "ler" not in provas: return "ler"
    if provas["ler"] != {"estado": "OK"}: return "concluir"
    if "validar" not in provas: return "validar"
    return "concluir"

TOOLS = {
    "ler": lambda e: {"estado": e["estado"]},
    "validar": lambda e: {"teste": e["teste"]},
}

if __name__ == "__main__":
    import json
    for estado in [{"estado":"OK","teste":"PASS"}, {"estado":"OK","teste":"FAIL"}]:
        m = Missao("DEMO")
        status = executar(m, planejar, estado, TOOLS)
        print(json.dumps({"status":status,"journal":m.journal}, ensure_ascii=False))
