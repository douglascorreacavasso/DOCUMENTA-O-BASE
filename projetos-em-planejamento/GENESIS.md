# GÊNESIS — Motor de Evolução Criativa

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="../imagens-dos-programas/INV64%20-%20G%C3%8ANESIS/INV64-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20G%C3%8ANESIS.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV64 - GÊNESIS](../imagens-dos-programas/INV64%20-%20G%C3%8ANESIS/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (semente e árvore ramificada) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.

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

## Continuidade V0.6.0 — 17/12/2026
Versão experimental local, baseada no ZIP V0.5 preservado. Repositório independente consultado novamente: 404; criação indisponível no conector. Código ainda não publicado.
- Bancada 13: lotes de campanhas independentes por processos CPU, até 16 trabalhadores, 32 sementes e 160.000 avaliações por lote. Persistência SQLite separada, reabertura, exportação JSON e inspeção individual de campanhas. Ilhas internas continuam intercaladas; não há comprovação de speedup ou GPU.
- Bancada 09: novo domínio geométrico trajectory3d (12 parâmetros, quatro pontos intermediários), verificação da distância ponto-segmento e obstáculo esférico de raio 0,25 + margem 0,05; projeção ortográfica rotacionável. Não é física dinâmica nem certificação.
- Integração efetivamente executada: SciPy 1.17.0, método scipy_lhs usando scipy.stats.qmc.LatinHypercube. Avaliação, QD e Pareto continuam próprios. Testes de estratificação e reprodutibilidade. Tentativa de instalar pyribs, DEAP e pymoo falhou; POET/TeachMyAgent permanecem não incorporados.
- Bancada 10: benchmark V6 com 4 domínios, 4 métodos, 10 sementes e 512 avaliações por execução: 160 experimentos, 81.920 avaliações. Cobertura média 3D: aleatório 46,7%, MAP-Elites próprio 53,3%, novidade própria 48,1%, SciPy LHS 48,0%. Não demonstra superioridade universal.
- Bancada 12: exportação e importação de candidato JSON, esquema genesis.candidate/v1, origem declarada, domínio e vetor numérico. POST /api/validate recalcula métricas e viabilidade, devolve SHA-256 e indicação de pré-validação; não autentica origem nem incorpora candidato automaticamente. Nenhum programa beneficiário alterado ou conectado.
- Bancada 15: reabertura do histórico clássico. API local com validação de Host/Origin, Content-Type, limite de corpo, IDs e exclusão mútua de execução; POST /api/batch, GET /api/batch/history e GET /api/batch/history/{id}. Não expor em rede. Lote síncrono; cancelamento via Studio pendente.
- Build Windows corrigido para incluir Studio, assets e SciPy, mantendo AppId do instalador; versão 0.6.0. Script não compilado/homologado no Windows. Portal raiz continua informativo.
- Evidências locais: 31/31 testes, 16/16 bancadas renderizadas, zero exceções JS, teste de exportação/reabertura, SciPy, lote CPU, rotação 3D e contrato JSON. Navegador renderizou a interface real com ponte para API Python devido à limitação de loopback; testes em Linux. Capturas, logs, CSV e JSON no pacote local, não publicados como binários.
- Pendências de conclusão: bibliotecas oficiais selecionadas e licenças, evolução aberta avançada, paralelismo interno/GPU e controle de recursos, dinâmica 3D, conexões efetivas com beneficiários, modo aula completo, cancelamento e recuperação, instalador Windows compilado/testado, atualização automática e rollback, PTSA e Protocolo Universal integral, aprovação visual e publicação do código. A ficha anterior V0.5 é histórica; esta seção prevalece no estado corrente.

## Continuidade V0.7.0 — rodada 1/5 — 17/12/2026
- Fonte publicada **parcialmente**, em [codigo-fonte/GENESIS/V0.7](../codigo-fonte/GENESIS/V0.7/README.md), no próprio OBase; não é o Studio completo. Módulos reais de física, atualização, launcher, benchmark, scripts Windows e CSV. Repositório independente não localizado; criação indisponível no conector. ZIP integral entregue localmente, versões V0.5/V0.6 preservadas. O futuro repo deve ser GENESIS-Motor-de-Evolucao-Criativa.
- Física dinâmica numérica 2D: quatro massas de 1 kg, seis molas amortecidas/atuadas, largura e altura evolutivas, 14 genes, gravidade 9,81 m/s², contato com solo, atrito de Coulomb μ=0,8, integração semi-implícita dt=0,005 s, 600 passos. Fitness medido = deslocamento do centro de massa em metros. Não é heurística geométrica, física 3D, nem ensaio de robô real. Aba 09 contém execução, gráfico e replay exportável.
- A/B CPU pareado (5 sementes, 24 indivíduos, 12 gerações + inicial, 312 avaliações/campanha): 10 campanhas, 3.120 avaliações + 10 replays. Motor próprio 1,928084 ± 0,251287 m, 1,575726 s/campanha; SciPy 1.17.0 Differential Evolution 1,690138 ± 0,346217 m, 1,660627 s/campanha. Motor próprio venceu 4/5 sementes; não prova superioridade geral. DEAP adaptador opcional não validado, instalação indisponível; pymoo/EvoTorch/pyribs/POET/TeachMyAgent pendentes.
- Backend NumPy 2.3.5 e PyTorch 2.10.0 CPU reais; em lote de 128, 600 passos, 0,17179 s vs 0,36251 s, diferença máxima 2,09e-14 m. CUDA não disponível neste ambiente; opção automática e fallback NumPy, teste de falha injetada aprovado. Validar na NVIDIA 12 GB do titular. Não há benchmark GPU nem promessa de aceleração.
- Atualizador: slots versions/<versão>/GENESIS.exe, manifesto HTTPS + Ed25519, tamanho/SHA-256, autoteste, ponteiro atômico active.json, rollback pré-execução e após saída não zero. Testes reais da lógica com arquivos/manifestos de teste e subprocesso POSIX; rede e falha CUDA injetadas quando necessário, não equivalem a homologação Windows. Sem chave privada de produção, endpoint, release assinada ou migração legada validada. Instalador Inno Setup candidato não compilado.
- Evidências: 46/46 testes aprovados (31 anteriores preservados), 16/16 abas renderizadas, zero exceções JS, interface real com ponte para API local por restrição de loopback. CSV completo e gráfico no pacote local. SHA-256 do ZIP integral: 6d76f72c1bc0280db8b366a6928fd8671551585a9f12245f18118e869e0a22d4. A pasta pública contém o CSV por execução; o CSV por geração e demais evidências constam do ZIP.
- Rodada 2/5: homologar CUDA real, build Windows e troca assinada ponta a ponta, preservação de dados/rollback, integrar bibliotecas oficiais e expandir dinâmica 3D; publicação integral quando repo próprio estiver disponível. Sem status de produto final.
