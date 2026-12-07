# Chamada de ferramentas: com ou sem LangGraph

Complemento de *IA fazendo IA — ou quase*.

[Guia visual](index.html) · [Fluxograma SVG](fluxo-tool-calling.svg)

## Ideia principal

**Não é necessário LangGraph para oferecer ferramentas a um LLM, nem para organizar skills.** Uma *skill* pode ser um conjunto de instruções, recursos e procedimentos; uma *tool* é uma operação executável com entradas e saídas; **tool calling** é o mecanismo pelo qual o modelo solicita operações que um aplicativo ou ambiente de execução efetivamente realiza.

O LangGraph é **opcional**: útil quando precisamos de ciclos, rotas condicionais, estado compartilhado, persistência e supervisão de processos mais complexos.

Atenção: `bind_tools()` apresenta as ferramentas ao modelo, **mas não executa as funções por conta própria**. Um executor precisa interpretar a chamada, verificar argumentos/permissões, executar e devolver o resultado como mensagem de ferramenta.

## Fluxos comparados

**Sem LangGraph:** pedido → LLM sugere a ferramenta e os argumentos → aplicação valida → ferramenta executa → aplicação devolve o resultado → LLM monta a resposta.

**Com LangGraph:** pedido → nó LLM com `bind_tools()` → `tools_condition` seleciona a rota → `ToolNode` executa a chamada → resultado retorna ao estado → nó LLM decide resposta ou nova ferramenta.

Nenhuma das abordagens exige que uma *skill* seja escrita em LangGraph. Provedores de modelos diferentes implementam ferramentas por APIs distintas; verifique o contrato do SDK adotado.

## Três caminhos: execução local, na nuvem e híbrida

É possível construir agentes com ferramentas sem possuir um servidor próprio ou uma GPU dedicada. LangGraph pode organizar o fluxo de trabalho nos três cenários abaixo; também é possível usar outro orquestrador. **Orquestração e infraestrutura de execução são camadas diferentes.** O framework não fornece por si só capacidade computacional, acesso a hardware ou licenças de ferramentas.

| Camada | Local (ex.: IALabs) | Nuvem | Híbrida |
| --- | --- | --- | --- |
| Modelo | Local ou via API | Via API ou modelo hospedado | Local e/ou remoto |
| Orquestração | LangGraph ou outro runtime | LangGraph ou outro runtime hospedado | Local ou remota |
| Ferramentas | Funções Python, APIs e servidores MCP | APIs, MCP e executores remotos | Ferramentas locais e remotas |
| Execução | Computador próprio | Servidor, contêiner ou sandbox remoto | Conforme a tarefa |
| Estado e evidências | Disco e banco de dados locais | Armazenamento e checkpoints persistentes configurados | Persistência e sincronização controladas |
| Custo e controle | Hardware, energia, manutenção e eventuais APIs | Infraestrutura, tokens, armazenamento e tráfego | Combinação dos dois |

**Sem máquinas próprias:** um leitor pode iniciar com um LLM via API, um processo Python com LangGraph hospedado e ferramentas autorizadas. Git, testes, compilação, simulação e até síntese FPGA podem ser executados remotamente quando o ambiente dispõe dos programas, licenças, recursos e permissões necessários. Acesso a equipamentos físicos locais requer uma ponte ou serviço autorizado junto ao hardware. Não é preciso comprar uma GPU para experimentar a arquitetura.

**Com máquinas próprias:** os IALabs ilustram a alternativa de reaproveitar computadores para executar ferramentas, manter dados e evidências e eventualmente usar modelos locais. Isso permite maior controle sobre o ambiente, mas não elimina custos ou a necessidade de manutenção. Operar sem internet só é possível para as etapas que não dependem de serviços externos.

**Híbrido:** um orquestrador LangGraph pode encaminhar trabalhos para serviços na nuvem e, por meio de clientes MCP compatíveis, para servidores locais autorizados. É possível começar na nuvem e incorporar recursos próprios posteriormente. MCP é uma interface para disponibilizar ferramentas; LangGraph é uma opção para organizar a execução. Um não substitui o outro.

Em produção, configurar persistência e recuperação de estado, autorização por ferramenta, limites de execução, idempotência para operações com efeitos externos e armazenamento de evidências. Checkpoints não garantem, sozinhos, execução única de efeitos externos. Nunca exponha uma interface administrativa irrestrita à internet.

### Experimento proposto — orquestração comparativa

Sem substituir a infraestrutura existente, comparar um fluxo simples com o orquestrador atual e com LangGraph, utilizando o mesmo modelo, ferramentas autorizadas e entradas. Começar com uma ferramenta de leitura, depois uma compilação ou teste isolado. Verificar chamadas reais, resultado, hash do artefato, latência, custo, recuperação de falhas e ausência de efeitos duplicados. Repetir nos ambientes disponíveis. Só considerar uma migração se as evidências justificarem a mudança. **Proposta de estudo, ainda não executada nem homologada.**

Referências: [LangGraph — conceitos e execução](https://docs.langchain.com/oss/python/langgraph/overview), [LangSmith — infraestrutura de implantação](https://docs.langchain.com/langsmith/data-plane).

## Dois exemplos Python com a mesma ferramenta

Arquivos: [ferramenta.py](ferramenta.py), [sem_langgraph.py](sem_langgraph.py) e [com_langgraph.py](com_langgraph.py).

### Requisitos

Python 3.11+, um modelo de chat **compatível com tool calling**, credenciais e acesso de rede para o provedor escolhido. Os exemplos usam um provedor por conveniência, não por exigência técnica da arquitetura.

```bash
python -m pip install -U langchain-core langchain-openai langgraph
```

Configure as variáveis `OPENAI_API_KEY` e `OPENAI_MODEL` no ambiente de execução conforme as instruções do provedor. Nunca salve chaves no Git. O uso da API pode gerar custos.

**Opção A — sem LangGraph:**

```bash
python sem_langgraph.py
```

**Opção B — com LangGraph:**

```bash
python com_langgraph.py
```

Ambos devem demonstrar `somar(10, 20)` → **30** quando o modelo decidir executar a ferramenta. O modelo pode responder diretamente sem chamar a ferramenta; a solicitação e a execução devem ser verificadas no histórico/saída.

## O que conferir

- A ferramenta está disponível por **nome, descrição e esquema**.
- A operação foi realmente executada? O resultado foi `30`?
- O retorno recebido pelo modelo corresponde à execução? O código não executou nome de função arbitrário?
- A resposta final reflete o resultado observado e não apenas uma suposição do LLM?
- Para ferramentas com efeitos externos, implemente checagens de autorização, confirmação humana, logs e tratamento de falhas.

## Referências técnicas

- [LangChain — Tools](https://docs.langchain.com/oss/python/langchain/tools)
- [LangGraph — Quickstart e Graph API](https://docs.langchain.com/oss/python/langgraph/quickstart)
- [LangGraph — ToolNode e tools_condition](https://reference.langchain.com/python/langgraph.prebuilt/tool_node/tools_condition)

O roteiro é demonstrativo: **não há afirmação de teste com provedor remoto**. Execute localmente para confirmar as versões e o comportamento do modelo escolhido.
