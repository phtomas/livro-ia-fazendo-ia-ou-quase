"""Ensaio local com LangChain Core. Dados fictícios, sem API ou LLM."""
from hashlib import sha256
import json
from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, ConfigDict
from typing import Literal

class Parecer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    estado: Literal["OK", "REVISAR", "SEM_DADOS"]
    evidencia: str

def normalizar(registro):
    if not isinstance(registro, dict) or set(registro) != {"id", "leituras"}:
        raise ValueError("esquema inválido")
    if not isinstance(registro["id"], str) or not registro["id"].strip():
        raise ValueError("id inválido")
    leituras = registro["leituras"]
    if not isinstance(leituras, list) or any(type(x) is not int or x < 0 for x in leituras):
        raise ValueError("leituras devem ser inteiros não negativos")
    return {"id": registro["id"], "leituras": leituras.copy()}

def medir(d):
    return max(d["leituras"], default=None)

def evidenciar(d):
    payload = json.dumps(d, sort_keys=True, separators=(",", ":"))
    return sha256(payload.encode()).hexdigest()

def classificar(d):
    pico = d["pico"]
    return "SEM_DADOS" if pico is None else ("REVISAR" if pico >= 80 else "OK")

def python_direto(registro):
    d = normalizar(registro)
    medidas = {"pico": medir(d), "evidencia": evidenciar(d)}
    return Parecer(estado=classificar(medidas), evidencia=medidas["evidencia"])

# O modelo é substituído por uma regra explícita. Não há inferência.
parser = PydanticOutputParser(pydantic_object=Parecer)
prompt = ChatPromptTemplate.from_messages([
    ("system", "Classifique o ensaio. Formato: {formato}"),
    ("human", "{medidas}"),
]).partial(formato=parser.get_format_instructions())

def simulador(prompt_value):
    d = json.loads(prompt_value.to_messages()[-1].content)
    return json.dumps({"estado": classificar(d), "evidencia": d["evidencia"]})

cadeia = (
    RunnableLambda(normalizar)
    | RunnableParallel(pico=RunnableLambda(medir), evidencia=RunnableLambda(evidenciar))
    | RunnableLambda(lambda d: {"medidas": json.dumps(d)})
    | prompt
    | RunnableLambda(simulador)
    | parser
)

if __name__ == "__main__":
    for leituras in [[40, 45], [71, 80], []]:
        r = {"id": "BAN-01", "leituras": leituras}
        esperado = python_direto(r)
        obtido = cadeia.invoke(r)
        assert esperado == obtido
        print(obtido.model_dump_json())
