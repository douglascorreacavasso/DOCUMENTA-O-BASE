# Nível 0 — Triagem dos 217 candidatos MOTRIZ (candidato público, sem ativação)

**Publicação de documentação candidata, sem ativação nem alegação de homologação.** Nenhum candidato ou teste de terceiros foi executado, compilado, instalado ou importado para o MOTRIZ. Fontes, licenças e testes upstream foram consultados estaticamente por commits públicos. Teste encontrado ≠ prova executada. Provas abaixo são plano verificável para etapa N0; nada passa automaticamente ao N1.

## Cobertura e deduplicação
- 46 repositórios da varredura; 46 arquivos verificados segundo o relatório sanitizado. 67.386 entradas de arquivo nos 46 pacotes, 11.555 entradas em formatos originalmente suportados, 3.137 selecionadas, 3.128 módulos nativos, 217 candidatos. 39 projetos amostrados, não varridos integralmente. Zero candidato em POET, IceSL, Ozz e Recast não demonstra ausência de código aproveitável.
- 217 candidatos: 212 Python, 5 JavaScript e zero C/C++. 62 nomes de teste/benchmark pelo filtro lexical (não significa que os outros 155 sejam motores). Nenhum sinal de UI no classificador não significa ausência de código de interface.
- Licenças declaradas na coleta: MIT 78, BSD-3 19, Apache-2 55, própria/pendente 26, LGPL-3 17, LGPL-2.1 1, GPL-3 19, não declarada 2. São contagens de candidatos, não autorizações finais de redistribuir.
- Catálogo federado 610 slugs/680 contratos; dados sanitizados disponíveis: 587 slugs e 645 registros de variantes. Não há dados dos 23 slugs/35 variantes remanescentes; portanto dedupe contra a cobertura sanitizada, mais o índice dos 36 motores e os 8 propostos (dentro de 19 propostas). Não afirmo novidade global. Busca por nome/descrição/capacidade/contratos normalizados, seguida de inspeção semântica dos vizinhos. Um match exato CQD score no catálogo; outros são vínculos funcionais, não igualdade de código comprovada. A revisão futura deve comparar fingerprints/código e contratos reais, incluindo os ausentes.
- O conjunto de 8 propostos inclui REFERENCIAL, CONCORDIA, DIAFRAGMA, SELADOR, LACUNA, CARTÓRIO, FOLGA, MANDATO; seus objetivos foram considerados. Caderno de Prova é composição proposta e recebe infraestrutura de teste, não um nono motor.
- Shortlist de 13 itens: 11 da coleta/sua fonte adjacente e 2 recuperação de C++ (Ozz/Recast). Fontes upstream pinadas no momento da auditoria; o relatório de arquivo saneado não traz commit, logo NÃO presumir que seu snapshot corresponde ao upstream pinado. A comparação de versões fica como gate.
- 10 itens têm arquivo de teste upstream diretamente relevante lido; 1 possui teste auxiliar (Recast/Detour) e exige teste integral; 2 têm fixtures próprias propostas (segment tree e SAM2 RLE). Todos os 13 são review-only; **0 executados** nesta etapa.

## Shortlist com contrato, prova e dedupe

### 1. CQD score — reusar contrato existente; prioridade P1 (benchmark)
- **Contrato proposto:** descritores/medidas, alvos e limiares; escore e cobertura; parâmetros e seed explícitos.
- **Teste N0 proposto:** arquivo de prova upstream com casos de 1/2 elites, formas incompatíveis e norma L1; fixture próprio 2 pontos com resultado manual e permutação invariável.
- **Dedupe/decisão:** Catálogo: contrato CQD score já identificado nos metadados; CARDUME usa diversidade; não criar novo motor. A função já aparece na federação, verificar fingerprint e interface.
- **Fonte oficial fixada:** [icaros-usc/pyribs/ribs/archives/_cqd_score.py](https://github.com/icaros-usc/pyribs/blob/29fa9b0b85b6623f8e0384c910c6f5bfffcdaac0/ribs/archives/_cqd_score.py); [teste upstream](https://github.com/icaros-usc/pyribs/blob/29fa9b0b85b6623f8e0384c910c6f5bfffcdaac0/tests/archives/cqd_score_test.py); [licença MIT](https://github.com/icaros-usc/pyribs/blob/29fa9b0b85b6623f8e0384c910c6f5bfffcdaac0/LICENSE). Pin `29fa9b0b85b6`.

### 2. Árvore de segmentos para amostragem e agregação — P2 candidato auxiliar provisório; não registrar novo ainda
- **Contrato proposto:** array de pesos/valores finitos, atualizar índice, consultar soma/mínimo de intervalo, localizar prefixo; índice/resultado determinístico.
- **Teste N0 proposto:** sem teste dedicado identificado no repo; fixture próprio vetor 8, comparação linear em todas as faixas/1000 atualizações, pesos zero/índice fora; rejeitar NaN.
- **Dedupe/decisão:** não há hit lexical exato nos 587; comparar replay/seletores existentes (Dreamer), ESCADA e memória; possível utilitário interno (não motor independente).
- **Fonte oficial fixada:** [flowersteam/TeachMyAgent/TeachMyAgent/students/openai_baselines/common/segment_tree.py](https://github.com/flowersteam/TeachMyAgent/blob/ce153440840a7073849112b868d82ed5231ff1a2/TeachMyAgent/students/openai_baselines/common/segment_tree.py); sem teste direto localizado; [licença MIT](https://github.com/flowersteam/TeachMyAgent/blob/ce153440840a7073849112b868d82ed5231ff1a2/LICENSE). Pin `ce153440840a`.

### 3. ADWIN — mudança de distribuição — P1 reusar / benchmark
- **Contrato proposto:** série de observações finitas + delta; janela adaptativa, sinal de mudança, estimativa e largura.
- **Teste N0 proposto:** upstream regressão mudança no índice esperado e série estável; fixture próprio 500 amostras estáveis, salto fixo, atraso <= alvo pré-definido, falsos alarmes explícitos.
- **Dedupe/decisão:** MNEMOS e VIGÍLIA já têm drift; CERTEZA/ORÁCULO são confiança, não substituir. Fonte concreta ADWIN é descoberta adjacente ao candidato abstrato drift_detector.py.
- **Fonte oficial fixada:** [online-ml/river/river/drift/adwin.py](https://github.com/online-ml/river/blob/ed6c09f224fec43e4d86689f0863a510fa3fa077/river/drift/adwin.py); [teste upstream](https://github.com/online-ml/river/blob/ed6c09f224fec43e4d86689f0863a510fa3fa077/tests/drift/test_adwin_regression.py); [licença BSD-3-Clause](https://github.com/online-ml/river/blob/ed6c09f224fec43e4d86689f0863a510fa3fa077/LICENSE). Pin `ed6c09f224fe`.

### 4. NURBS: avaliar curva/superfície — P1 candidato auxiliar provisório
- **Contrato proposto:** grau/knots/pontos de controle/pesos/u,v; posição/derivada e status de domínio; não editar modelo persistente.
- **Teste N0 proposto:** testes upstream curva, superfície e derivada; própria linha/curva quadrática, pontos finais, knot inválido; erro relativo vs valor analítico, unidades explícitas.
- **Dedupe/decisão:** sem hit lexical NURBS no catálogo sanitizado; comparar família CAD/ORIGAMI/36 GARra/FOLGA/REFERENCIAL apenas se contrato equivaler; metadados ausentes não provam novidade.
- **Fonte oficial fixada:** [CadQuery/cadquery/cadquery/occ_impl/nurbs.py](https://github.com/CadQuery/cadquery/blob/5d71e5f8fefd399a12443bba4a87f6506992d7a0/cadquery/occ_impl/nurbs.py); [teste upstream](https://github.com/CadQuery/cadquery/blob/5d71e5f8fefd399a12443bba4a87f6506992d7a0/tests/test_nurbs.py); [licença Apache-2.0 (LICENSE)](https://github.com/CadQuery/cadquery/blob/5d71e5f8fefd399a12443bba4a87f6506992d7a0/LICENSE). Pin `5d71e5f8fefd`.

### 5. Solver de esboço CAD — P2 adaptador de ATLAS e afins
- **Contrato proposto:** entidades 2D e restrições de distância, coincidência, tangência, ângulo/raio; solução e residual por restrição, inviável explícito.
- **Teste N0 proposto:** upstream test_constraint_validation/test_constraint_solver; fixture próprio triângulo e círculo tangente; restrições incompatíveis não produzir solução aprovada; residual <= tolerância.
- **Dedupe/decisão:** ATLAS restrições é vizinho amplo; FOLGA propaga tolerância e REFERENCIAL muda eixos, não equivalem solver; confirmar se já existe CAD solver antes de registrar.
- **Fonte oficial fixada:** [CadQuery/cadquery/cadquery/occ_impl/sketch_solver.py](https://github.com/CadQuery/cadquery/blob/5d71e5f8fefd399a12443bba4a87f6506992d7a0/cadquery/occ_impl/sketch_solver.py); [teste upstream](https://github.com/CadQuery/cadquery/blob/5d71e5f8fefd399a12443bba4a87f6506992d7a0/tests/test_sketch.py); [licença Apache-2.0 (LICENSE)](https://github.com/CadQuery/cadquery/blob/5d71e5f8fefd399a12443bba4a87f6506992d7a0/LICENSE). Pin `5d71e5f8fefd`.

### 6. Mesh simplifier com atributos/contornos — P1 adaptador LAPIDADOR
- **Contrato proposto:** vértices/índices/atributos e erro alvo; malha reduzida, erro e mapa; preservar bordas/material quando solicitado.
- **Teste N0 proposto:** upstream simplificação, borda bloqueada, atributos; fixture cubo/aberto UV próprio: faces, borda, componentes, erro Hausdorff amostrado, limite de volume; não presumir que não fecha furos.
- **Dedupe/decisão:** LAPIDADOR 36 já diminui triângulos com erro/volume; nenhuma duplicação; usar comparação A/B e métricas extras.
- **Fonte oficial fixada:** [zeux/meshoptimizer/js/meshopt_simplifier.js](https://github.com/zeux/meshoptimizer/blob/67a14bf4845963b35b67f857234ab3baf62260d9/js/meshopt_simplifier.js); [teste upstream](https://github.com/zeux/meshoptimizer/blob/67a14bf4845963b35b67f857234ab3baf62260d9/js/meshopt_simplifier.test.js); [licença MIT](https://github.com/zeux/meshoptimizer/blob/67a14bf4845963b35b67f857234ab3baf62260d9/LICENSE.md). Pin `67a14bf48459`.

### 7. Comparação probabilística de registros — P1 adaptador SÓSIA
- **Contrato proposto:** registros fictícios, colunas/comparadores, limiares e configuração; níveis de comparação/pares candidatos com explicabilidade; sem dados pessoais.
- **Teste N0 proposto:** upstream teste distância de pares; fixture IDs sintéticos com duplicatas e homônimos; precision/recall/F1 e falsos positivos, sem persistir dados.
- **Dedupe/decisão:** SÓSIA 36 já resolve cadastros duplicados; CONCORDIA é conflito de revisores, DIAFRAGMA grupos de treino, não duplicar.
- **Fonte oficial fixada:** [moj-analytical-services/splink/splink/internals/comparison_library.py](https://github.com/moj-analytical-services/splink/blob/0f7d6296c8d6678675f9d25cabd5d194476159b8/splink/internals/comparison_library.py); [teste upstream](https://github.com/moj-analytical-services/splink/blob/0f7d6296c8d6678675f9d25cabd5d194476159b8/tests/test_comparison_lib.py); [licença MIT](https://github.com/moj-analytical-services/splink/blob/0f7d6296c8d6678675f9d25cabd5d194476159b8/LICENSE). Pin `0f7d6296c8d6`.

### 8. CP-SAT restrições discretas — P1 adaptador ATLAS
- **Contrato proposto:** variáveis inteiras e restrições booleanas/lineares, objetivo, timeout, seed/workers; feasible/optimal/infeasible/unknown e objetivo/bound.
- **Teste N0 proposto:** upstream variáveis e constraints; fixture 6 trabalhos, 2 máquinas com ótimo enumerado; timeout/insatisfatível distinto de ótimo; sem prometer solução ótima sem prova formal.
- **Dedupe/decisão:** ATLAS objetivo/restrição e ESCADA agenda didática; FOLGA tolerâncias, MANDATO autorizações; não converter MANDATO em execução, usar instâncias fictícias.
- **Fonte oficial fixada:** [google/or-tools/ortools/sat/python/cp_model.py](https://github.com/google/or-tools/blob/2c61db315f4f5ad2ac2aed73abc1daabedfdedaf/ortools/sat/python/cp_model.py); [teste upstream](https://github.com/google/or-tools/blob/2c61db315f4f5ad2ac2aed73abc1daabedfdedaf/ortools/sat/python/cp_model_test.py); [licença Apache-2.0](https://github.com/google/or-tools/blob/2c61db315f4f5ad2ac2aed73abc1daabedfdedaf/LICENSE). Pin `2c61db315f4f`.

### 9. RLE de máscaras binárias — P2 utilitário de ÍRIS/SEGUIDOR, não novo motor
- **Contrato proposto:** máscara H×W em bool, codificar/decodificar RLE + área; informar ordem e tamanho, rejeitar contagens negativas/tamanho incompatível no adaptador.
- **Teste N0 proposto:** teste direto não localizado upstream; fixture própria máscara 1×1, vazio, cheia, assimétrica e esparsa; bit a bit ida/volta, área exata; CPU, sem checkpoint/modelo.
- **Dedupe/decisão:** ÍRIS segmentação, SEGUIDOR rastreia máscara; CONCORDIA guarda diferenças de revisões, LACUNA audita fragmentos, RLE somente serializa máscara.
- **Fonte oficial fixada:** [facebookresearch/sam2/sam2/utils/amg.py](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/utils/amg.py); sem teste direto localizado; [licença Apache-2.0](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/LICENSE). Pin `2b90b9f5ceec`.

### 10. Adstock/Hill de série temporal — P2 candidato de MARKETING, não novo até auditar
- **Contrato proposto:** série não negativa, lag, alpha e parâmetros de saturação; série transformada e parâmetros; uso exclusivo em séries sintéticas/autorizadas.
- **Teste N0 proposto:** upstream decay single/multi, lag zero e alpha zero; fixture impulso com soma e monotonicidade analítica, teste fora de domínio; comparação extrapolação sem afirmar causalidade.
- **Dedupe/decisão:** marketing existente e CAUSA são vizinhos; licença Apache, não copiar modelo completo; confirmar MOTOR/receita de carryover em catálogo antes de cadastrar.
- **Fonte oficial fixada:** [google/meridian/meridian/model/adstock_hill.py](https://github.com/google/meridian/blob/bd907b353b9d8847c4aa28bc25eaa69ed79a7e00/meridian/model/adstock_hill.py); [teste upstream](https://github.com/google/meridian/blob/bd907b353b9d8847c4aa28bc25eaa69ed79a7e00/meridian/model/adstock_hill_test.py); [licença Apache-2.0](https://github.com/google/meridian/blob/bd907b353b9d8847c4aa28bc25eaa69ed79a7e00/LICENSE). Pin `bd907b353b9d`.

### 11. Testes por propriedades e redução de contraexemplos — P1 infraestrutura de prova, não núcleo
- **Contrato proposto:** propriedade declarada sobre gerador próprio, seed/budget; falha mínima reproduzível e resultado; sem executar código de terceiros indiscriminadamente.
- **Teste N0 proposto:** upstream testes de shrink, flakiness e corpus; fixture próprio propriedade falsa e redução determinística com seed; timeout distinguido; executar futuramente em sandbox.
- **Dedupe/decisão:** Caderno de Prova composição já proposta, DIAFRAGMA separa datasets; Hypothesis é ferramenta de teste; MPL 2.0 preservar arquivos e notas; não registrar como motor de domínio.
- **Fonte oficial fixada:** [HypothesisWorks/hypothesis/hypothesis/src/hypothesis/core.py](https://github.com/HypothesisWorks/hypothesis/blob/4003edf239e77e9fd5d179fa009e241992173613/hypothesis/src/hypothesis/core.py); [teste upstream](https://github.com/HypothesisWorks/hypothesis/blob/4003edf239e77e9fd5d179fa009e241992173613/hypothesis/tests/conjecture/test_engine.py); [licença MPL-2.0 (LICENSE.txt, exceções por arquivo)](https://github.com/HypothesisWorks/hypothesis/blob/4003edf239e77e9fd5d179fa009e241992173613/LICENSE.txt). Pin `4003edf239e7`.

### 12. Ozz — amostra/mistura/transformações de pose — P1 corrigir parser; adaptar COREÓGRAFO/AVATAR após prova
- **Contrato proposto:** esqueleto próprio, animação e tempo normalizado, pesos de blend; transformações locais/modelo, status validação; arquivo de saída opcional só autorizado.
- **Teste N0 proposto:** upstream SamplingJob 0/1/2 chaves, blend pesos/normalização, local-to-model transformação; fixture 2 joints + poses conhecidas: erro posição/rotação, extremidades, rejeição de skeleton inválido, não atravessar piso (COREÓGRAFO) separadamente.
- **Dedupe/decisão:** zero candidatos da varredura por parser; COREÓGRAFO e AVATAR 36 já cobrem mistura/animar; usar runtime/benchmark opcional, sem contar novo motor.
- **Fonte oficial fixada:** [guillaumeblanc/ozz-animation/include/ozz/animation/runtime/sampling_job.h](https://github.com/guillaumeblanc/ozz-animation/blob/744eb9d99f606eda849acb0b1204f7a3dc20bca1/include/ozz/animation/runtime/sampling_job.h); [teste upstream](https://github.com/guillaumeblanc/ozz-animation/blob/744eb9d99f606eda849acb0b1204f7a3dc20bca1/test/animation/runtime/sampling_job_tests.cc); [licença MIT (LICENSE.md)](https://github.com/guillaumeblanc/ozz-animation/blob/744eb9d99f606eda849acb0b1204f7a3dc20bca1/LICENSE.md). Pin `744eb9d99f60`.

### 13. Recast/Detour — gerar malha navegável e consultar caminho — P1 corrigir parser; adaptar SENDA/AVATAR após prova
- **Contrato proposto:** triângulos próprios, raio/altura/passo, origem/fim, filtro; malha navegável, corredor e caminho ou sem caminho; medir alcance, aplicação limitada a cenas virtuais autorizadas.
- **Teste N0 proposto:** upstream encontrado teste auxiliar convex-poly e corredor, não prova integral findPath; fixture sala, obstáculo, porta bloqueada, dois raios de agente: conectividade, distância vs A* simples, zero segmentos fora da navegação.
- **Dedupe/decisão:** SENDA e AVATAR 36 já navegam cenário; DetourCrowd/TileCache só após prova separada. Zero candidatos por parser; não registrar novo.
- **Fonte oficial fixada:** [recastnavigation/recastnavigation/Detour/Include/DetourNavMeshQuery.h](https://github.com/recastnavigation/recastnavigation/blob/9f4ce64458dfae86e1239c525ddc219c4e9e06f1/Detour/Include/DetourNavMeshQuery.h); [teste upstream](https://github.com/recastnavigation/recastnavigation/blob/9f4ce64458dfae86e1239c525ddc219c4e9e06f1/Tests/Detour/Tests_Detour.cpp); [licença Zlib](https://github.com/recastnavigation/recastnavigation/blob/9f4ce64458dfae86e1239c525ddc219c4e9e06f1/License.txt). Pin `9f4ce64458df`.


## Rejeições e filas que não viram novos motores
- CQD score, ADWIN, meshoptimizer, Splink, CP-SAT, Ozz, Recast: já cobertos ou vizinhos fortes; manter apenas referência, backend ou benchmark. Não publicar outro motor com nome novo antes de um contrato realmente distinto.
- Testes, demos, CLIs, scripts de treinamento, adapters de framework e utilitários genéricos: usar casos de regressão e contratos quando úteis; não chamar de motores. 62 candidatos com nomes test/benchmark. Exemplos: MuJoCo web client test, PyVista conftest, Faiss smoke GPU, Nautilus backtest surface test e DoWhy tests; são provas/infraestrutura, não novas capacidades.
- PySR mutation/type specs: depende de Julia/runtime e existe HEUREKA; revisão de interface/licenciamento e comparação, não ativação automática.
- MaterialX mxspec/viewer: gerador de documentação/especificação e UI não são um motor PBR independente; a trilha de grafo de material exigiria contrato de validação específico e teste.
- Lenia GIFEncoder: serialização de GIF já genérica; não interpretar como novo motor Lenia. Modelos completos de aprendizagem, simuladores e dependências pesadas ou ambientes sensíveis: fora desta rodada estática. Reavaliar somente atividades seguras, autorizadas e com fixtures sintéticas.
- PrintOpt tem licença não declarada, 2 candidatos; bloquear reutilização/redistribuição até informação formal. Volco/FullControl/Argus sob GPL, Revolve2/Nautilus/Sofa sob LGPL: licença não significa proibição absoluta, mas exige revisão de compatibilidade, código e distribuição antes de usar; não absorver trechos por conveniência.
- Argus prepare_dataset (source split): vizinho direto do DIAFRAGMA; usar apenas ideia funcional/documentação e prova independente, sem duplicar. Também não incorporar pipelines de classificação/exportação de dados ou ferramentas de rede que requeiram credenciais.
- Qlib/HFTBacktest/Skfolio/Abides: sobreposição LASTRO/ARENA; somente simulação com dados autorizados no escopo futuro, não inferir aplicação financeira nem executar mercados.
- Ferramentas de teste ativo de rede e fluxos de autenticação: excluídas desta rodada, sem alvo, credenciais, execução ou detalhes operacionais.
- A lista restante após shortlist fica pendente de revisão puramente estática. Rejeitar ativação agora não afirma inutilidade futura.

## Ozz e Recast — recuperação de C/C++ sem executar terceiros

Upstream oficial lido por árvore Git com commits fixados (não o snapshot original): Ozz 711 blobs, **375 arquivos C/C++/headers**, incluindo 69 testes e 110 arquivos em vendor/extern; Recast 210 blobs, **131 arquivos C/C++/headers**, incluindo 9 testes. O relatório anterior havia visto apenas 1/5 arquivos em linguagens suportadas, 0 candidatos. Isso explica a lacuna do extrator, não uma contagem de motores.
- Ozz licença MIT explícita mesmo com GitHub NOASSERTION. Mais fontes: [BlendingJob](https://github.com/guillaumeblanc/ozz-animation/blob/744eb9d99f606eda849acb0b1204f7a3dc20bca1/include/ozz/animation/runtime/blending_job.h), [testes blending](https://github.com/guillaumeblanc/ozz-animation/blob/744eb9d99f606eda849acb0b1204f7a3dc20bca1/test/animation/runtime/blending_job_tests.cc), [testes local-to-model](https://github.com/guillaumeblanc/ozz-animation/blob/744eb9d99f606eda849acb0b1204f7a3dc20bca1/test/animation/runtime/local_to_model_job_tests.cc). O runtime é renderer-agnostic; toolchain/samples e vendor devem ficar separados.
- Recast licença Zlib: atribuição, alterações identificadas, aviso preservado. [Recast API](https://github.com/recastnavigation/recastnavigation/blob/9f4ce64458dfae86e1239c525ddc219c4e9e06f1/Recast/Include/Recast.h), [Detour API](https://github.com/recastnavigation/recastnavigation/blob/9f4ce64458dfae86e1239c525ddc219c4e9e06f1/Detour/Include/DetourNavMeshQuery.h), [teste de corredor](https://github.com/recastnavigation/recastnavigation/blob/9f4ce64458dfae86e1239c525ddc219c4e9e06f1/Tests/DetourCrowd/Tests_DetourPathCorridor.cpp). Recast gera malha; Detour consulta; Crowd/TileCache separados; não chamar tudo de uma única prova.

### Plano de extrator estático N0 (projeto, não código executado)
1. **Ingestão segura:** arquivos de origem explícita, hashes, commit, licença raiz e por arquivo, limites por arquivo/total/tempo/memória/compressão; rejeitar symlink/hardlink, dispositivos, paths absolutos, '..', anexos/formatos binários. Não ler configurações pessoais, caches, credenciais ou dados produtivos. Marcar licença não resolvida ou origem incerta como bloqueio.
2. **Cobertura:** .c/.cc/.cpp/.cxx/.h/.hh/.hpp/.hxx/.inl e módulos .ixx/.cppm como candidatos sintáticos. Priorizar include/src core, depois tests, separar docs/examples e vendor. Sem CMake/configure/make/build, sem executar compile_commands, sem código gerado por build; analisar manifestos como texto.
3. **Parser seguro:** AST C/C++ somente em bytes já lidos, preferencialmente parser de gramática revisada/versão fixa e instalado em ambiente isolado (ex. Tree-sitter); nada de invocar o compilador ou carregar plugins, rodar preprocessor, seguir includes do sistema, expandir macros, interpretar templates por execução. Se ausente, inventário lexical limitado explicitamente marcado incompleto, não autorização de inclusão.
4. **Símbolos:** namespaces, structs/classes e métodos, funções livres, sobrecargas/assinaturas, templates/qualificadores, parâmetros/retornos/exceções, ranges de fonte e hashes. Distinguir declaração, definição, header-only, import e wrapper; marcar macros e código de compilação condicional como não resolvidos. Relação header/implementation e include graph somente para caminhos relativos válidos no conjunto autorizado; não abrir includes externos automaticamente.
5. **Contrato:** mapear entradas/saídas por tipos públicos e docs, ownership/validade, erros/timeout, unidades, dependências localizadas. Cuidado com ponteiros, spans, alocação e API C ABI; contrato proposto não é prova de segurança. Mapear teste upstream pela referência de símbolo/nome, não executar testes automaticamente. Distinguir licença/ABI de terceiros e do wrapper.
6. **Dedupe:** normalizar namespace + função + assinatura/tipos + efeito declarado + hash de source/header + teste; comparar 610/36/8 incluindo metadados ausentes. Agrupar sobrecargas em família e evitar contar headers, templates ou testes como motores. Exigir semântica realmente distinta para candidato novo; caso contrário adapter/referência.
7. **Testes do extrator próprio:** fixtures C/C++ curtas escritas por nós: overload, namespace, template, macro, função de ponteiro, header/body, comentário/string falsa, código truncado, include proibido/escape e arquivo grande. Exigir extração de símbolos esperados (precision/recall), ranges/assinaturas iguais, zero abertura externa e zero processos filhos; medir cobertura de declaração versus confirmação de função e contagem de conflitos; comparar lexical/AST no mesmo conjunto. Somente depois ler passivamente os headers públicos fixados Ozz/Recast, sem executá-los.
8. **Gate posterior N0:** para cada contrato, licença confirmada, fonte exata e origem, fixture própria, execução isolada permitida e prova comparável (sem terceiros executados nesta rodada), resultado e evidência. Nunca promover para N1 apenas por pontuação, compilação ou teste solto.

## Próximo passo (dependente da revisão)
Consolidar os 23 slugs/35 variantes ausentes no catálogo sanitizado, corrigir o extrator C/C++ com fixtures próprias, mapear as duas bibliotecas e selecionar apenas diferenças demonstráveis de interface/algoritmo. Manter a shortlist na fila N0, não criar 13 motores, não instalar, não publicar alterações de produção, não integrar Nerael.

