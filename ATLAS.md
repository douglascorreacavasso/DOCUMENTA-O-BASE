# ATLAS — Motor Universal de Otimização

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV76%20-%20ATLAS/INV76-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20ATLAS.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV76 - ATLAS](imagens-dos-programas/INV76%20-%20ATLAS/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (esfera armilar com A dourado e órbitas ciano) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.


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

## Atualização — Rodada 04, versão local 0.4.0 (17/12/2026)
- Bancada 06 Materiais: solver de polígonos simples côncavos/convexos, Shapely 2.1.2/GEOS, duas ordens de busca em grade limitada, rotações 0/90/180/270, folga entre peças. A bancada 02 retangular permanece disponível.
- Contrato JSON: kind nesting2d, width, height, gap, parts com id, vertices e angles opcionais. Validação em passagem separada reconstrói as geometrias, verifica contenção, colisão dos interiores, distância mínima e IDs; utiliza a mesma biblioteca geométrica. Limites: 30 peças, 100 vértices por peça, sem furos, folga de borda, DXF/SVG ou rotações livres. Resultado heurístico FEASIBLE, não ótimo certificado.
- Testes executados nesta rodada: 39 testes formais (38 aprovados, 1 ignorado por OR-Tools ausente), incluindo 30 instâncias aleatórias em um teste. Navegação 22/22, 12 bancadas com execução de modelos/cenários, importação, exportação e rejeição de JSON inválido aprovadas. Exemplo de seis peças: uma chapa, ocupação 46,47%, referência também uma chapa, resultado validado. Capturas reais Linux/Xvfb; navegador passou apenas por verificação sintática JavaScript. Windows e GPU pendentes.
- Código, capturas, documentação detalhada, hash e evidências consolidados no ZIP local ATLAS_0.4.0_Pacote_Local.zip. O repositório próprio não foi criado: a conexão disponível permite escrever arquivos em repositórios existentes, mas não criar repositórios. A publicação desta documentação central foi realizada separadamente, sem substituir outros documentos.
- Próximas prioridades: otimização espacial 3D, certificação OR-Tools e integração evolutiva, instalador Windows e certificação PTSA.

## Atualização — ATLAS 0.5.0, rodadas 05–09 (parciais), 17/12/2026

A versão local preserva o código 0.4.0, a identidade visual, 22 bancadas e evidências históricas. Foram acrescentados seis contratos JSON 1.0, totalizando 13 tipos de problemas:

| Contrato | Implementação e limite |
|---|---|
| packing3d | Caixas ortogonais, até 60 peças, rotações, folga, contenção e colisões; heurística geométrica, sem gravidade/apoio/malhas |
| diversity | Arquivo de diversidade inspirado em MAP-Elites, benchmark quadrático, até 10 mil avaliações, semente e cobertura; não é pyribs/pymoo integrado |
| cvrp | Frota homogênea, capacidade, demanda, depósito e rotas euclidianas; best-fit e 2-opt, até 150 clientes; sem mapas viários, tráfego ou janelas de tempo |
| queue_sim | Simulação FIFO determinística, até 1.000 trabalhos e 20 cenários; espera e makespan; sem SimPy ou incerteza |
| compute_alloc | Alocação MILP de lote simultâneo por capacidade CPU/RAM/VRAM, elegibilidade e custo fixo; até 80 tarefas e 20 máquinas, sem telemetria |
| energy_dispatch | Despacho temporal MILP de rede, solar e bateria, limites, tarifas, eficiências e reserva final; até 96 períodos; sem previsão ou medição |

Validação separada de restrições e objetivos, preservação do TSP legado, exemplos e acesso por CLI/API local. Evidências executadas: 65 testes formais (64 aprovados, 1 ignorado por OR-Tools ausente), 1.250 casos em baterias de estresse (750 legados/reexecutados, 400 novos dos quatro primeiros motores e 100 novos de recursos/energia comparados a oráculos), sem falhas. 22 capturas reais do desktop Linux/Xvfb, 14 bancadas com modelos executados, importação/exportação e TSP legado aprovados. Seis novos contratos exercitados pela API local. Exemplos sintéticos: 3D 1 volume e ocupação 39,46%; diversidade 64/64 células, custo 9 → 0,0361; CVRP 81,019 → 77,523; FIFO 22,33 → 1 unidade média de espera; recursos custo ótimo do modelo 8; energia 25 → 16,148 unidades monetárias. Não extrapolar para produção. Pacote local ATLAS_0.5.0_Pacote_Local.zip, documentação docs/RODADA_05.md, evidências evidence/v05 e SHA-256.

Pendências: memória adaptativa/projetos nomeados, conectores reais do ecossistema, benchmarks públicos MIPLIB/PSPLIB, dependências externas opcionais não integradas, modelos físicos 3D, telemetria, teste de navegador, Windows/GPU, compilação do instalador e validação de atualização/rollback/PTSA. Repositório próprio ainda não encontrado na busca desta rodada; código permanece local. Esta atualização documental não equivale a publicação ou certificação final do programa.

## Atualização — ATLAS 0.6.0, rodada 1/5 (17/12/2026)

Base 0.5.0 preservada; 14 tipos de problema, 22 bancadas. Novidades: distância TSPLIB EUC_2D, portfolio NN+2opt, contrato continuous de funções clássicas, memória SQLite opt-in, ponte Infinity local e início de instalador/update.

### Benchmarks executados (CPU Linux)
| Problema | Melhor conhecido | ATLAS | Gap | ATLAS ms | Baseline SciPy |
|---|---:|---:|---:|---:|---:|
| TSPLIB eil51 | 426 | 431 | 1,174% | 29,932 | 614 |
| TSPLIB berlin52 | 7542 | 7711 | 2,241% | 32,507 | 10402 |
| TSPLIB st70 | 675 | 690 | 2,222% | 58,418 | 874 |
| Sphere D5 | 0 | 1,16e-16 | n/a | 10,291 | 1,56e-7 |
| Rosenbrock D5 | 0 | 2,24e-11 | n/a | 58,258 | 0,285 |
| Rastrigin D5 | 0 | 2,98488 | n/a | 57,271 | 5,65731 |
| Ackley D5 | 0 | 1,58e-8 | n/a | 65,346 | 0,0036816 |

TSPLIB95: instâncias públicas reais, ótimos publicados em https://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/tsp/TSP-BEST.html ; 8 partidas, custo inteiro. Baseline combinatório MST preorder SciPy (heurística simples), não OR-Tools. Contínua: funções clássicas não deslocadas, medianas 5 sementes, teto 2000 avaliações, baseline differential_evolution SciPy. Gap relativo indefinido quando ótimo zero; erro absoluto = valor obtido. COCO/BBOB oficial e OR-Tools não instaláveis no ambiente; não são certificados. Piloto e dados brutos preservados.

### Memória e A/B
Perfis gravados dos 14 tipos com validação, escolha ativa e warm start em rotas e contínua apenas. 15 rotas perturbadas após treino congelado: 8 vitórias, 7 empates, 0 derrotas; ganho médio relativo 1,07179%, mediana de latência 20,213 → 40,237 ms. Controle igualando 8 partidas: 5 vitórias, 9 empates, 1 derrota; ganho médio 0,28244%. Contínua: 12 pares com sementes de teste, 7 melhores, 2 empates, 3 piores, mesmas funções (não generalização). Persistência SQLite, fallback sem memória quando DB indisponível. Demais 12 tipos: histórico, seleção ativa pendente.

### Integração real
Cliente CLI Arquiteto Infinity publicado em [integrations/infinity_atlas.py](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/blob/main/integrations/infinity_atlas.py), [commit 86532e6](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/commit/86532e647929523ae9432ff88bc24083cbc81540). Blob remoto cee031a0167eea6250c9dff2878347f9822475e5 idêntico ao cliente local. Cliente em processo separado chamou API HTTP real de loopback; exemplo sintético de 4 tarefas, 3 agentes, makespan 12, OPTIMAL por HiGHS, checagem adicional pelo cliente. Rejeição de token incorreto testada. Não altera agendador principal nem executa modelos IA. CERBERUS não localizado.

### Regressão, instalador e artefatos
80 testes registrados: 79 aprovados, 1 ignorado (CP-SAT ausente), 0 falhas. 1.250 casos de estresse anteriores reexecutados sem falhas; navegação/capturas desktop Linux 22/22, 14 bancadas com modelos executados, alternativa contínua e warm start comprovados. Autoteste fonte do entrypoint exit 0. Receita PyInstaller/Inno Setup com pré-teste e backup; protótipo manual de troca atômica e rollback testado em filesystem Linux com check injetado. Não compilado em Windows; atualização automática, manifesto autenticado, GPU, navegador (apenas sintaxe JS), PTSA e Protocolo Universal pendentes.

Pacote local ATLAS_0.6.0_Pacote_Local.zip (298 arquivos): SHA-256 `117ae2391566e67f6853a8417cedc7bfe0fcd1bff332663d4e94b2905ee92295`. Bundle Git local ATLAS_0.6.0_Historico.bundle, commit de desenvolvimento `3d5570ffbb1d5b3f8e74f7516e7a3dc7e95f0e2c`, snapshot 0.5.0 `1a71e79ad1bae112219d9f099386b8fdbcd11355`, tag v0.6.0. SHA-256 do bundle `3186de4a2bd84f9a3485d2545f54c2419e34afd6c81934ee120a73c82fdb7282`. Bundle contém commits locais, não publicação do app. Repositório ATLAS-Otimizacao-Universal ainda não localizado; operação de criar repositório não disponível no conector. Criar vazio, branch main, sem README/licença inicial, importar bundle conforme docs/PUBLICAR.md.

Pendências: BBOB/CEC oficiais, MIPLIB/PSPLIB/OR-Library, ampliar benchmarks e A/B cegos; adaptação ativa aos 12 tipos restantes; conexões com agendador Infinity e demais programas; bibliotecas externas opcionais e licenças; Windows/GPU, instalador único, atualização/rollback real e certificação. Não é release final.
