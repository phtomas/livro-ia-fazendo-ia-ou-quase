# Atualizações e erratas

Início: 14/11/2026. Este é um registro vivo. **ERRATA** corrige um erro de edição publicada; **ATUALIZAÇÃO** descreve uma mudança posterior; **NOTA DE COMPATIBILIDADE** informa limitações de versão; **SUGESTÃO** apresenta uma alternativa.

| Código | Tipo | Registro | Estado |
|---|---|---|---|
| ATU-001 | Atualização | Fluxos de publicação de GPTs, plugins e skills, inclusive pacotes ZIP, variam por plataforma e data. Conferir instruções oficiais atuais, em vez de presumir compatibilidade. | Verificação específica pendente |
| ATU-003 | Tutorial | Utilizar pastas fictícias `laboratorio-ia/entrada`, `saida` e `evidencias`, sem depender de caminhos específicos do computador. | Convenção documentada |
| ATU-004 | QR Codes | Links estáveis por capítulo, com guias e evidência antes da impressão. | Em implantação |

| ATU-005 | Laboratório | Integração dos 21 exercícios ao catálogo da Pages; 14 ensaios Python locais, 7 investigações e modelos públicos. | Publicado em 16/11/2026; testes reais em plataformas dependem de ensaio separado |
| ATU-006 | Compatibilidade | Para executar os exemplos dos capítulos 9–21 no kit, utilize `python laboratorio/kit-do-leitor/executar.py --capitulo N --saida ../ensaio-N`. O exemplo automatizado usa dados fictícios e não substitui o teste sobre a obra. | Corrigido no site; nota editorial para futuras tiragens |
| ATU-007 | Evidências | Registro de teste automatizado offline com indicação de suite, data, repositório e limitações; testes em ChatGPT/Claude/Gemini permanecem separados. | Evidência limitada publicada; validação interplataforma pendente |

| ATU-009 | Navegação | Menu de cinco seções unificado nas páginas principais, 21 capítulos e complementos; verificação automatizada de regressão de links e aba ativa. | Correção publicada; comportamento visual em navegador sujeito a revisão |

| ATU-010 | Acessibilidade | Contraste e tamanho dos rótulos laterais, avisos e metadados revisados; escala de fonte 16–19 px e reorganização da coluna lateral em larguras médias. Testes de cores WCAG AA e legibilidade executados automaticamente, inspeção visual permanece complementar. | Correção de CSS e verificador reproduzível |

Para relatar um erro, informe edição, capítulo, seção, comportamento observado e passos de reprodução, sem inserir dados pessoais.

## Histórico editorial de novidades

Curadoria inicial reconstruída do histórico Git em 08/12/2026. Datas em America/Sao_Paulo (registro no Git, não confirmação independente de deploy). Cada linha representa uma mudança relevante ao leitor, agrupando commits da mesma entrega. Não é um inventário de todos os commits. Notas iniciais sem data individual ficam fora da contagem. A página HTML contém o arquivo canônico de cartões: o painel das últimas cinco e o menu com contagens são gerados automaticamente dele, sem API externa. A cada publicação, inserir o cartão em sua seção data-day (criar seção se necessário), em ordem decrescente, com data, descrição, tipo, link direto e evidência no registro abaixo. Conferir a existência do destino e a navegação. Não registrar como publicado o que ainda está pendente.

| Data | Atualização | Destino | Evidência Git |
|---|---|---|---|
| 27/12/2026 | Decodificação na bancada — ensaio com probabilidades fictícias | [Abrir](complementos/llm-40-perguntas/index.html#ensaio-decodificacao) | [45196f84a207](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/45196f84a20713acebda28ea5a0218e612104692); testes offline executados |
| 26/12/2026 | Ollama na bancada — protocolo de homologação | [Abrir](laboratorio/ia-local/homologacao-modelos.html) | [e7f63c0ee0e1](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/e7f63c0ee0e1e8b2b0ce6fd822cf719948916beb); roteiro proposto, não benchmark executado |
| 17/12/2026 | LangChain na bancada | [Abrir](complementos/langchain-na-bancada/index.html) | Material autoral e ensaio registrados nesta mudança Git |
| 17/12/2026 | IA agêntica com evidências | [Abrir](complementos/ia-agentica-com-evidencias/index.html) | Material autoral e ensaio registrados nesta mudança Git |
| 15/12/2026 | MCP na prática: arquivos, falhas e evidências | [Abrir](complementos/10-conceitos-mcp/index.html#operacao-arquivos) | Ampliação registrada nesta mudança Git |
| 10/12/2026 | Os sete estágios da IA | [Abrir](videos/index.html#complementar-sete-estagios-ia) | [5090026cd1e5](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/5090026cd1e566164862e881d2f10bedb2bfdab4) |
| 10/12/2026 | Construa um segundo cérebro com IA | [Abrir](videos/index.html#complementar-segundo-cerebro) | [af26261f2452](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/af26261f245276a95feaf4481d4d3468fab977fe) |
| 09/12/2026 | IA aprendendo com os próprios erros | [Abrir](videos/index.html#complementar-ia-aprende-com-erros) | [1c534a6fc7ad](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/1c534a6fc7ad29afe0e34d6f5af71f4e759c4ef0) |
| 08/12/2026 | Correção do Pix: valor personalizado no portal | [Abrir](apoie/index.html) | Registro desta mudança; teste bancário pendente |
| 08/12/2026 | Apoie o Laboratório Vivo — Pix voluntário | [Abrir](apoie/index.html) | Registro desta mudança |
| 08/12/2026 | Novo painel de atualizações | [Abrir](ATUALIZACOES_E_ERRATAS.html#arquivo) | Registro desta mudança |
| 08/12/2026 | RAG, CAG e KAG | [Abrir](complementos/rag-cag-kag/index.html) | [e0b79d858c9a](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/e0b79d858c9a) |
| 07/12/2026 | Agentes locais, na nuvem e híbridos | [Abrir](complementos/tool-calling-com-ou-sem-langgraph/index.html#tres-caminhos) | [e975697fb28a](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/e975697fb28a) |
| 28/11/2026 | Mapa navegável do ecossistema de IA | [Abrir](complementos/mapa-ecossistema-ia/index.html) | [cdd86a9d1ded](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/cdd86a9d1ded) |
| 27/11/2026 | Prompts verificáveis | [Abrir](complementos/prompts-verificaveis/index.html) | [22225688c879](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/22225688c879) |
| 22/11/2026 | LLMs explicados — estudo auditado | [Abrir](complementos/estudo-auditado-llms/index.html) | [a48fbb6ccdc3](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/a48fbb6ccdc3) |
| 22/11/2026 | 10 conceitos essenciais de MCP | [Abrir](complementos/10-conceitos-mcp/index.html) | [55dcb4f39c49](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/55dcb4f39c49) |
| 21/11/2026 | IA local privada, passo a passo | [Abrir](laboratorio/ia-local/index.html) | [2829536d8a6e](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/2829536d8a6e) |
| 21/11/2026 | Crie seu primeiro agente de IA | [Abrir](laboratorio/agente-matinal/index.html) | [09c89338e7c4](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/09c89338e7c4) |
| 21/11/2026 | Cinco sistemas de IA | [Abrir](complementos/cinco-sistemas-ia/index.html) | [fe20140a4abb](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/fe20140a4abb) |
| 20/11/2026 | Caderno visual de IA e ML | [Abrir](complementos/caderno-visual-fundamentos-ia-ml/index.html) | [1ae1317caf56](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/1ae1317caf56) |
| 20/11/2026 | Os quatro níveis da IA | [Abrir](videos/index.html#complementar-quatro-niveis-ia) | [1a9defc53bc9](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/1a9defc53bc9) |
| 20/11/2026 | Anatomia de um agente de IA | [Abrir](videos/index.html#complementar-anatomia-agente) | [10934b26e7cc](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/10934b26e7cc) |
| 20/11/2026 | Biblioteca dos livros do autor | [Abrir](livros/index.html) | [4db8eaa866d9](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/4db8eaa866d9) |
| 20/11/2026 | 20 arquiteturas de redes neurais | [Abrir](complementos/20-arquiteturas-redes-neurais/index.html) | [f02c51a33963](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/f02c51a33963) |
| 19/11/2026 | Mapa integrado da inferência de LLMs | [Abrir](complementos/llm-40-perguntas/index.html) | [0110c69b16b9](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/0110c69b16b9) |
| 19/11/2026 | 100 ideias de prompts | [Abrir](complementos/100-ideias-de-prompts/index.html) | [9b05af530008](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/9b05af530008) |
| 19/11/2026 | 30 estratégias de prompts | [Abrir](complementos/30-estrategias-de-prompts/index.html) | [11f4fc08744e](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/11f4fc08744e) |
| 18/11/2026 | Nove fórmulas das redes neurais | [Abrir](complementos/formulas-redes-neurais/index.html) | [b08cdca563f4](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/b08cdca563f4) |
| 17/11/2026 | Guias HTML para leitura | [Abrir](laboratorio/kit-do-leitor/index.html) | [939858c8fe71](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/939858c8fe71) |
| 17/11/2026 | Fundamentos de Machine Learning | [Abrir](complementos/fundamentos-machine-learning-para-llms/index.html) | [c6a54167ccb7](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/c6a54167ccb7) |
| 17/11/2026 | As nove camadas do ecossistema de IA | [Abrir](complementos/stack-llm-ia-generativa-2026/index.html) | [01bcc5eb553c](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/01bcc5eb553c) |
| 17/11/2026 | IA, ML, DL, GenAI, LLMs, RAG e agentes | [Abrir](complementos/panorama-ia-ml-dl-genai-llm-rag-agentes/index.html) | [14f9c60e8ad3](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/14f9c60e8ad3) |
| 17/11/2026 | Tool Calling: com ou sem LangGraph | [Abrir](complementos/tool-calling-com-ou-sem-langgraph/index.html) | [cc06395d8063](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/cc06395d8063) |
| 17/11/2026 | Oito abordagens para agentes | [Abrir](complementos/modelos-e-sistemas-para-agentes/index.html) | [93cd25682ac7](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/93cd25682ac7) |
| 17/11/2026 | 120 conceitos essenciais de LLMs | [Abrir](complementos/llm-120-conceitos/index.html) | [76f86150a12f](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/76f86150a12f) |
| 17/11/2026 | Especial TK2000 | [Abrir](videos/index.html#especial-tk2000) | [46b5bee65c57](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/46b5bee65c57) |
| 17/11/2026 | Videoteca: cinco módulos | [Abrir](videos/index.html#modulo-01) | [6119287142a9](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/6119287142a9) |
| 16/11/2026 | Laboratório RAG na prática | [Abrir](laboratorio/rag-pratico/index.html) | [b7c654abb2f5](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/b7c654abb2f5) |
| 16/11/2026 | Contraste e legibilidade | [Abrir](ATUALIZACOES_E_ERRATAS.html#nota-atu-010) | [e8f2fc159271](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/e8f2fc159271) |
| 16/11/2026 | Menu persistente | [Abrir](ATUALIZACOES_E_ERRATAS.html#nota-atu-009) | [ca966a1b1b09](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/ca966a1b1b09) |
| 16/11/2026 | Testes com prova e limites | [Abrir](laboratorio/EVIDENCIAS.html) | [fef7f4b1e517](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/fef7f4b1e517) |
| 16/11/2026 | Livro e kit público: caminhos diferentes | [Abrir](laboratorio/COMPATIBILIDADE.html) | [fef7f4b1e517](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/fef7f4b1e517) |
| 16/11/2026 | Os 21 laboratórios no portal | [Abrir](laboratorio/README.html) | [63b6b6befbdd](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/63b6b6befbdd) |
| 16/11/2026 | Arquitetura de um pipeline RAG | [Abrir](complementos/rag-pipeline/index.html) | [d67509a931e0](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/d67509a931e0) |
| 16/11/2026 | 40 perguntas essenciais sobre LLMs | [Abrir](complementos/llm-40-perguntas/index.html) | [4453e4cd2c84](https://github.com/phtomas/livro-ia-fazendo-ia-ou-quase/commit/4453e4cd2c84) |
