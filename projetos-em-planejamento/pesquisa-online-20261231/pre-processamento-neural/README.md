# Pré-processamento neural de pesquisa — 20 rodadas

184 fontes canônicas únicas, 38 namespaces de programas e 49 títulos no caderno R3 (33 tema direto, 16 referências cruzadas não validadas). Dados preparatórios; não são treinamento, pesos, execução de hipóteses, importação nem certificação. Não usar dados reais, biometria, segredos ou conteúdo protegido. Os 174 testes e hipóteses permanecem não executados/não comprovados.

Os arquivos de cada programa são projeções do conjunto central, não contagens independentes. Cada fonte é identificada por SHA-256 da URL canônica, e o manifesto retém URL original, direitos e proveniência. Os relatos de publicações e sínteses autorais não são verdades independentes. A situação de publicação Git não confirma a hipótese.

A partição candidata global agrupa conservadoramente fontes por domínio/publicador, DOI explícito quando extraível, co-citação e par não direcionado de entidades para não vazar relações inversas. Aliases bibliográficos desconhecidos requerem revisão humana; ausência de vazamento conhecido não é garantia de ausência de equivalência semântica. 36 grupos: 27 desenvolvimento, 3 validação, 6 avaliação. Apenas 3/38 projeções contêm os três splits; 35/38 têm insuficiência de grupos. Não reamostrar nem falsificar holdout. As arestas elegíveis indicam apenas evidência de referência/relato, não rótulo de verdade nem autorização de treinamento. Nenhum exemplo negativo inferido de arestas ausentes.

Validação: `python verify_dataset.py` dentro da pasta; 39/39 pastas verificadas. Testes comuns: `python -m unittest -v test_research` na pasta central (18/18). A geração `project.py` requer os rascunhos normalizados com hashes fixados; não roda/importa grafo vivo. `coverage-caderno-R3.json` é auditoria temática, não implementação.

Identidades confirmadas: P05 OFICINA (anterior ECONSTRUTOR, somente cruzamento); P06 OFICINA DE FÁBRICAS (anterior FCONSTRUTOR, ID e pasta de pesquisa preservados); ROBOFICINA continua distinto. Nenhum projeto, fonte ou aresta acrescentado por renomeação.
