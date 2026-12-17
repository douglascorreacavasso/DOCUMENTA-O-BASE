# GÊNESIS — Motor de Evolução Criativa
**Ficha técnica de fundação e continuidade — 17/12/2026 — V0.5.0 experimental local**

Autor/titular: Douglas Corrêa Cavasso. Prioridade: altíssima. Repositório independente pretendido: `GENESIS-Motor-de-Evolucao-Criativa`. Consulta autenticada retornou 404 para este nome e GENESIS; a conexão não oferece criação de repositórios. Publicação do código-fonte próprio ainda não realizada. Esta ficha é documentação pública do planejamento e da evolução local, não homologação nem afirmação de existência de repositório.

## Objetivo e identidade
Gerar alternativas, criar desafios progressivos, experimentar e preservar famílias de soluções, em vez de reduzir tudo a uma única vencedora. Evolução aberta, qualidade/diversidade, currículo e transferência. O motor é independente de LLM e deve atender CAIN, BIM, XODÓ, NERAEL, PLAYER e ROBOFICINA mediante contratos versionados, sem modificar esses produtos unilateralmente. Não representa inteligência geral nem garante evolução ilimitada.
Ícone próprio: semente e árvore ramificada. Paleta V3: #92F1BC (verde), #D9BC70 (dourado), #61C4AE (ciano), #142E29 (painel), #071614 (fundo). Design futurista científico; referência de organização funcional HeuristicLab, não fork nem cópia direta. Ícones PNG, ICO e SVG e capturas históricas acompanham pacote local; não enviados como binários nesta publicação.

## Arquitetura
Entrada: domínio, objetivo, orçamento, semente e configuração. Geração de candidatos → avaliação de viabilidade, qualidade e descritores → arquivo de elites por nicho e frente de Pareto → memória e genealogia → professor adaptativo → propostas de desafios e transferência reavaliada → repetir até orçamento. Candidatos inviáveis não entram no arquivo. Toda sondagem e transferência conta no orçamento. Exportação e escolha humana precedem integração externa.
```mermaid
flowchart TD
 A[Objetivo e orçamento] --> B[Desafios iniciais]
 B --> C[Ilhas evolutivas]
 C --> D[Mutação e recombinação]
 D --> E[Avaliação]
 E --> F{Viável?}
 F -- Sim --> G[Arquivo QD e Pareto]
 F -- Não --> H[Registro de rejeição]
 G --> I[Memória e genealogia]
 H --> I
 I --> J{Orçamento esgotado?}
 J -- Não --> K[Professor adaptativo e transferência reavaliada]
 K --> B
 J -- Sim --> L[Exportação e validação]
 L -. Contratos futuros .-> M[CAIN / BIM / XODÓ / NERAEL / PLAYER / ROBOFICINA]
```
Módulos: gênese, curiosidade, novidade, mutação, recombinação, diversidade, seleção multiobjetivo, coevolução, currículo, transferência, experimentação, aprendizagem, ilhas, genealogia, memória, metacognição experimental, validação, interoperabilidade, controle operacional e observabilidade.

## Bancadas
1. Central de evolução; 2. Configuração experimental; 3. Mapa de diversidade; 4. Árvore genealógica; 5. Laboratório de desafios; 6. Aprendizagem; 7. Transferência; 8. Multiobjetivo; 9. Simulador 2D/3D; 10. Comparativo; 11. Banco de conhecimentos; 12. Integrações; 13. Monitor de processamento; 14. Validação; 15. Histórico; 16. Preferências e modo aula. Navegação e renderização V4 foram registradas como testadas; não significa que todas as funções internas estejam prontas. Simulação 3D, integração externa e modo aula completo pendentes.

## Pesquisa e estratégia de fusão
Um aplicativo único, motores por adaptadores/processos, dependências isoladas; não fundir códigos indiscriminadamente. Fontes candidatas, não dependências validadas:
| Tecnologia | Aplicação / fonte |
|---|---|
| pyribs | QD e arquivo de elites: https://github.com/icaros-usc/pyribs ; https://docs.pyribs.org/ |
| POET / Enhanced POET | Coevolução aberta: https://github.com/uber-research/poet ; https://arxiv.org/abs/1901.01753 ; https://proceedings.mlr.press/v119/wang20l.html |
| TeachMyAgent | Currículo: https://github.com/flowersteam/TeachMyAgent ; https://proceedings.mlr.press/v139/romac21a.html |
| minimax / DCD | Geração adaptativa de ambientes: https://github.com/facebookresearch/minimax ; https://github.com/facebookresearch/dcd |
| QDax / EvoJAX / EvoTorch | Aceleração e neuroevolução: https://github.com/adaptive-intelligent-robotics/QDax ; https://github.com/google/evojax ; https://github.com/nnaisense/evotorch |
| DEAP / pymoo | Operadores genéticos e Pareto: https://github.com/DEAP/deap ; https://github.com/anyoptimization/pymoo |
| Nevergrad / Optuna | Otimização e comparação: https://github.com/facebookresearch/nevergrad ; https://github.com/optuna/optuna |
| Gymnasium / MiniGrid / PettingZoo | Contratos de ambientes e agentes: https://github.com/Farama-Foundation/Gymnasium ; https://github.com/Farama-Foundation/Minigrid ; https://github.com/Farama-Foundation/PettingZoo |
| SB3 / CleanRL | Aprendizagem por reforço: https://github.com/DLR-RM/stable-baselines3 ; https://github.com/vwxyzjn/cleanrl |
| MuJoCo / dm_control / Evolution Gym | Simulação e morfologia: https://github.com/google-deepmind/mujoco ; https://github.com/google-deepmind/dm_control ; https://github.com/EvolutionGym/evogym |
| HeuristicLab / Optuna Dashboard / MLflow / Aim | Organização e visualização: https://github.com/heal-research/HeuristicLab ; https://github.com/optuna/optuna-dashboard ; https://github.com/mlflow/mlflow ; https://github.com/aimhubio/aim |
| Cytoscape.js / Plotly.js | Genealogia e gráficos: https://github.com/cytoscape/cytoscape.js ; https://github.com/plotly/plotly.js |
| GAMA / jMetal | Simulação multiagentes e otimização: https://github.com/gama-platform/gama ; https://github.com/jMetal/jMetal |

### Fontes oficiais e acadêmicas independentes do GitHub
Pagmo/Pygmo (ESA, https://www.esa.int/gsp/ACT/open_source/pagmo/): ilhas; ECJ (George Mason, https://people.cs.gmu.edu/~eclab/projects/ecj/): coevolução; MOEA Framework (https://moeaframework.org/): multiobjetivo; NetLogo BehaviorSpace (https://docs.netlogo.org/behaviorspace.html): populações; GAMA (https://gama-platform.org/): ambientes; Evolving Objects (https://eodev.sourceforge.net/): operadores C++; Golly (https://golly.sourceforge.io/): autômatos; COCO/BBOB (https://coco-platform.org/): benchmarking; HeuristicLab (https://dev.heuristiclab.com/trac.fcgi/): laboratório visual; Inria Flowers (https://flowers.inria.fr/software/): currículo; Jenetics (https://jenetics.io/), MASON (https://people.cs.gmu.edu/~eclab/projects/mason/), Avida-ED (https://avida-ed.github.io/): experimentação complementar. Revisar versão, licença, dependências, redistribuição e compatibilidade antes da incorporação; HeuristicLab GPL exige atenção específica. Licença do código próprio a definir pelo titular.

## Histórico de desenvolvimento local
- V0.1: fundação original Python, arquivo de diversidade, mutação, recombinação, genealogia e checkpoint.
- V0.2: laboratório multidomínio, frente de Pareto, SQLite, exportação e comparação; 90 experimentos sintéticos registrados.
- V0.3: Studio web local com 16 bancadas, paleta e ícone, arquitetura e capturas.
- V0.4: campanhas 2D com obstáculos variáveis, ilhas intercaladas sequencialmente, professor heurístico e transferência reavaliada; benchmark anterior 40 campanhas × 4096 = 163840 avaliações; 21 testes reportados. Não é implementação oficial de POET ou TeachMyAgent.
- V0.5: continuidade local a partir do ZIP V0.4, execução de campanhas independentes por processos CPU (não paralelismo interno das ilhas), sementes distintas, ordem determinística, hash sem tempos, limite de 160 mil avaliações por lote e exportação atômica JSON. 24 testes aprovados; oito campanhas de 4096 avaliações = 32768, quatro PIDs distintos observados. Não demonstra ganho de velocidade nem validação Windows ou GPU. Preservadas as 16 abas; lote via CLI, sem nova homologação visual.
Domínios atuais: superfície matemática, trajetórias 2D e estruturas paramétricas sintéticas. Avaliação de estruturas não constitui certificação mecânica. Resultados comparativos não provam superioridade geral.
A instalação de bibliotecas externas falhou em rodada anterior; adaptador pyribs não validado; demais motores oficiais são candidatos. Não publicar dependências de terceiros como se integradas.

## Operação local
Python 3.10+; extrair pacote. `INICIAR_STUDIO.bat` ou `python studio_server.py` para Studio em loopback; banco local SQLite. `python -m unittest discover -s tests -v` para regressão. V0.5: `python -m genesis.parallel --seeds 41 42 43 44 --budget 4096 --workers 4 --output campanhas.json`. Dados de experiências ficam locais; revisão de privacidade antes da publicação de evidências e bases. Os binários, ZIP e capturas não estão neste repositório documental.
API anterior: POST /api/campaign com seed, budget, islands, teacher e transfer; GET /api/campaign/history e /api/campaign/history/{id}. Contratos para outros produtos ainda futuros.

## Roadmap e critérios PTSA
1. Criar repositório independente quando houver operação de criação e autorização de acesso; publicar fonte e documentação revisadas, preservar V0.4 e V0.5; verificar commit e árvore.
2. Adaptadores reais pyribs/DEAP/pymoo com testes de conformidade e licenças; falha explícita se dependência ausente.
3. POET/TeachMyAgent/minimax em ambiente isolado, comparar com baselines sob orçamento igual.
4. Lotes e ilhas em CPU/GPU, limites configuráveis para RAM/VRAM, cancelamento e recuperação. Configuração-alvo 32 GB RAM e GPU 12 GB, ainda não validada.
5. Simulação 3D e contratos com beneficiários; validação de transferência e falhas.
6. Completar bancadas, modo aula, interface e capturas reais; executar teste limpo.
7. Instalador Windows único com atualização e rollback; index raiz apenas portal de download, não aplicação; não homologado.
8. Auditoria do [Protocolo Universal](../PROTOCOLO.md) e [PTSA](../PTSA_PROTOCOLO_V1.0.md), testes de estresse, evidências, licenças, revisão e release. Nenhuma release final confirmada.
Esta ficha não substitui o Word mestre nem autoriza renumerar projetos existentes. Registro provisório até a confirmação do repositório próprio.