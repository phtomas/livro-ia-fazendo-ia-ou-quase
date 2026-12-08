# RAG, CAG e KAG — três estratégias de conhecimento externo

Complemento original de IA fazendo IA — ou quase.

Três estratégias complementares para usar conhecimento externo sem retreinar o modelo. A escolha depende do tamanho, estabilidade e relações do corpus, dos requisitos de latência e da qualidade observada. Nenhuma garante exatidão.

## RAG — recuperar

Uma base ampla ou atualizada pode ser consultada sob demanda. Indexe fontes e metadados, recupere os trechos relevantes e acrescente-os ao contexto de geração. A busca pode ser lexical, vetorial ou híbrida.

Exemplo: localizar a pinagem de um CI em manuais versionados. Meça recall@k, acerto das citações, latência e atualização do índice.

## CAG — reutilizar contexto

Para uma coleção delimitada que cabe na janela de contexto, pré-processe um prefixo de conhecimento e reutilize seu cache KV quando o motor de inferência permitir. Não é treinamento nem memória durável. O custo de pré-processamento, o tamanho do cache, o limite de contexto e a invalidação após mudanças continuam relevantes.

Exemplo: consultar repetidamente um protocolo estável. Compare prefixo frio e quente, TTFT, tempo total, tokens processados e memória; confirme cache hit por telemetria, não apenas por velocidade.

## KAG — relacionar e inferir

O trabalho KAG de Liang e colaboradores combina grafo de conhecimento, recuperação vetorial, índices cruzados de trechos e raciocínio guiado por formas lógicas. Um grafo simples não equivale à implementação integral desse framework. Preserve a proveniência de entidades, relações e regras.

Exemplo: relacionar CI, pino, sinal, net, revisão de esquema e teste. Compare consultas de múltiplos saltos com RAG; verifique cada relação na fonte e recuse conclusões sem evidência.

## Protocolo científico

Protocolo proposto, não executado: use corpus fictício versionado, mesmo modelo e parâmetros, perguntas com respostas de referência (simples, multi-hop, sem resposta e fonte alterada). Compare baseline sem contexto, RAG, contexto integral sem cache, CAG com cache comprovado e grafo com proveniência. Separe preparação de consulta, repita pelo menos cinco vezes, registre mediana/p95, qualidade, cobertura das fontes, RAM/VRAM, custo e falhas. Controle acesso e invalide caches quando modelo, prefixo ou permissões mudarem. Resultados negativos também são evidências; nenhuma superioridade é pressuposta.

## Material existente

- [Pipeline RAG](../rag-pipeline/README.md)
- [Laboratório RAG](../../laboratorio/rag-pratico/README.md)
- [Tool calling](../tool-calling-com-ou-sem-langgraph/README.md)

## Fontes primárias

- [Lewis et al. (2020), Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Chan et al. (2024/2025), Don't Do RAG: When Cache-Augmented Generation is All You Need for Knowledge Tasks](https://arxiv.org/abs/2412.15605)
- [Liang et al. (2024), KAG: Boosting LLMs in Professional Domains via Knowledge Augmented Generation](https://arxiv.org/abs/2409.13731)

Nota editorial: síntese original baseada em fontes científicas; ficha de terceiros preservada separadamente no acervo privado, sem republicar sua imagem ou tradução. As hipóteses não constituem ensaios homologados.
