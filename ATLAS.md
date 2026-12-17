# ATLAS — Motor Universal de Otimização

**Autor:** Douglas Corrêa Cavasso  
**Prioridade:** Altíssima | **Data:** 17/12/2026 | **Base local:** 0.3.0  
**Repositório próprio previsto:** douglascorreacavasso/ATLAS-Otimizacao-Universal (ainda não localizado; consulta direta retornou 404). Esta ficha não indica publicação do aplicativo.

## Objetivo
Motor transversal para encontrar alocações eficientes de espaço, tempo, energia, materiais, processamento, tarefas e orçamento sob objetivos e restrições explícitos. Deve oferecer alternativas comparáveis, preservar rastreabilidade e distinguir ótimo certificado pelo solver, solução viável aproximada, inviabilidade e resultado desconhecido. Não substituir especialistas dos programas consumidores.

## Arquitetura
Entrada JSON 1.0 ou editor local → validação de contrato → seleção de solver → referência inicial → execução com limites de tempo e recursos → verificação independente da viabilidade e recálculo do objetivo → comparação/Pareto → SQLite/histórico → exportação JSON e API local. A verificação de viabilidade não constitui prova geral de ótimo. Cada adaptador deve declarar disponibilidade, versões, licença, limites e fallback; falhas devem ser explícitas. Preservar sementes, hashes e métricas. Não executar código arbitrário recebido em JSON.

## Bancadas
| Nº | Bancada | Estado na base local 0.3.0 |
|---|---|---|
|01|Central de otimização|Painel|
|02|Espaço 2D|Retângulos|
|03|Espaço 3D|Planejada|
|04|Tempo e planejamento|Agenda inteira, HiGHS e legado|
|05|Recursos computacionais|Exemplo MILP sintético|
|06|Materiais|Retângulos|
|07|Energia|Exemplo MILP sintético|
|08|Custos|Modelo linear inteiro|
|09|Rotas e logística|TSP euclidiano heurístico|
|10|Distribuição de tarefas|Elegibilidade, dependências, prazos|
|11|Otimização evolutiva|Planejada|
|12|Multiobjetivos|Pareto de candidatos fornecidos|
|13|Laboratório matemático|MILP|
|14|Laboratório de algoritmos|Optuna, função quadrática de teste|
|15|Simulador de cenários|Comparação estática|
|16|Aprendizado contínuo|Histórico, sem treinamento|
|17|Integrações|Diagnóstico/contratos|
|18|Visualizador de resultados|Resultado da sessão|
|19|Testes de estresse|Consulta de evidências|
|20|Modo aula|Guia local|
|21|Projetos e banco de dados|Histórico SQLite|
|22|Relatórios e exportação|JSON|

## Pesquisa e estratégia de reaproveitamento
Interface: mimetismo estrutural de [Optuna Dashboard](https://github.com/optuna/optuna-dashboard), [MiniZinc IDE](https://www.minizinc.org/software.html), [Deepnest](https://github.com/deepnest-next/deepnest/), [Timefold Quickstarts](https://github.com/TimefoldAI/timefold-quickstarts) e [OpenSolver](https://sourceforge.net/projects/opensolver/). Interface própria, não um fork. Integração por bibliotecas/adaptadores, preservando licenças.
| Área | Tecnologias e referências | Estado |
|---|---|---|
|Matemática|[SciPy](https://github.com/scipy/scipy), [HiGHS](https://highs.dev/)|Base local|
|Parâmetros|[Optuna](https://github.com/optuna/optuna)|Base local|
|Restrições|[OR-Tools](https://github.com/google/or-tools), [MiniZinc](https://www.minizinc.org/), [SCIP](https://scipopt.org/), [COIN-OR](https://www.coin-or.org/projects/), [Gecode](https://www.gecode.dev/), [GLPK](https://www.gnu.org/software/glpk/), [JuMP](https://jump.dev/)|CP-SAT adaptador não testado; demais candidatos|
|Espaço|[PackingSolver](https://github.com/fontanf/packingsolver), [libnest2d](https://github.com/tamasmeszaros/libnest2d), Deepnest, [Shapely](https://shapely.readthedocs.io/)|Nesting irregular próxima rodada; 3D posterior|
|Diversidade|[pyribs](https://github.com/icaros-usc/pyribs), [pymoo](https://github.com/anyoptimization/pymoo), [Nevergrad](https://github.com/facebookresearch/nevergrad), [BoTorch](https://github.com/meta-pytorch/botorch)|Candidatos|
|Logística|[VROOM](https://github.com/vroom-project/vroom), [OSRM](https://github.com/project-osrm/osrm-backend), [Timefold](https://github.com/TimefoldAI/timefold-solver)|Candidatos|
|Energia e simulação|[PyPSA](https://pypsa.org/), [SimPy](https://gitlab.com/team-simpy/simpy), [cuOpt](https://docs.nvidia.com/cuopt/)|Candidatos|
|Validação científica|[MIPLIB](https://miplib.zib.de/), [PSPLIB](https://www.om-db.wi.tum.de/psplib/), [NEOS](https://neos-server.org/neos/)|Benchmarks futuros; não enviar dados privados ao NEOS|

## Identidade e distribuição
Ícone próprio: esfera armilar com A dourado, órbitas ciano. Paleta: fundo #080F1D, navegação #0B1626, painel #14253A, ciano #54E3ED, dourado #F4C575, verde #79E4B6, roxo #9B86E8, texto #EAF4FF. Desktop nativo Tkinter, interface alternativa local em navegador ainda não certificada. Windows x64, instalador único EXE/MSI, ícone consistente, atualização/rollback e página raiz apenas para download. Instalador ainda não compilado.

## Integrações previstas
Mesa3D e ORIGAMI: chapas, moldes, orientação e folga; PLAYER e Studio Games: orçamento CPU/GPU/RAM e qualidade; Arquiteto Infinity: agentes/modelos/tokens/capacidades; Marketron: orçamento, cronogramas e campanhas; CAIN Autotelic: mundos paralelos; BIM: filas locais; ORFEU: processamento; OTA/OCROTA/VOTRA: parâmetros visuais; HEFESTO/MATERIA: engenharia e materiais; GÊNESIS/MNEMOS/ONÍRIA: alternativas, memória e previsão; CERBERUS/ARGOS: validação e investigação. Conexões reais pendentes. API de loopback com token, sem exposição pública.

## Execução da base local
Python 64 bits, ambiente virtual, instalar requirements.txt; executar `python -m atlas.studio_desktop`. CLI: `python -m atlas examples/assignment.json --output resultado.json --record`. Testes: `python -m unittest discover -s tests -v`. API: `python -m atlas.api`, ATLAS_TOKEN de pelo menos 24 caracteres, 127.0.0.1:8765. Histórico local SQLite. OR-Tools opcional em requirements-ortools.txt; fallback HiGHS. Não publicar tokens, bancos ou dados reais.

## Evidências históricas da entrega 0.3.0
Relatório anterior registra 30 testes formais aprovados e 1 ignorado (CP-SAT indisponível), 750 casos sintéticos de estresse, 100 comparações de planejamento com enumeração, navegação e capturas de 22 bancadas. Esses números são históricos, não certificação em produção. GPU e Windows não validados. Capturas, código e relatórios pertencem ao pacote local, não estão anexados nesta ficha.

## Plano de desenvolvimento
1. Preservar 0.3.0 e criar baseline de regressão.
2. Rodada 04: nesting 2D irregular, polígonos, rotação, folga, contenção e validação geométrica; formatos SVG/DXF posteriormente.
3. Rodada 05: espaço 3D, colisões e orientação.
4. Rodada 06: pyribs/pymoo e diversidade.
5. Rodadas 07–09: logística, simulação dinâmica, energia e processamento.
6. Rodadas 10–11: memória comparativa e conectores do ecossistema.
7. Rodada 12: benchmarks científicos, estresse e regressão.
8. Rodada 13: compilação e teste em Windows limpo, assinatura se disponível, atualizações e rollback, releases e evidências.
9. Aplicar Protocolo Universal e PTSA; registrar exceções, licenças e decisões.

## Critérios de aprovação
Solução verificável, restrições atendidas, objetivo recalculado, referência comparável, limites de tempo, rastreabilidade e ausência de regressão. Testar casos inválidos, inviáveis, extremos e determinismo. Não classificar interface estruturada como solver funcional nem heurística como ótimo global. Preservar versões anteriores, documentação, capturas reais e hashes dos artefatos.
