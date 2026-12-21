# MNEMOS — Motor de Aprendizado Contínuo

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="../imagens-dos-programas/INV30%20-%20MNEMOS/INV30-I00%20-%20ICONE%20oficial%20-%20MNEMOS.png" width="56" align="left"> Ícone oficial: ícone já existente no repositório do programa.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV30 - MNEMOS](../imagens-dos-programas/INV30%20-%20MNEMOS/LEIA-ME.md) · 0 imagens.


Autor do projeto: Douglas Corrêa Cavasso. Atualização: 17/12/2026.

Repositório oficial: https://github.com/douglascorreacavasso/MNEMOS-Motor-de-Aprendizado-Cont-nuo

Documento consolidado de arquitetura, pesquisa, integração e histórico técnico. Os trechos históricos sobre desenvolvimento privado descrevem o estado na época de cada rodada. A documentação, o núcleo Python e o Studio local de 14 bancadas foram publicados no repositório oficial na rodada 05. A sincronização de todos os artefatos binários, a validação integral no Windows e o instalador permanecem pendentes.


---

## Arquitetura

# MNEMOS — arquitetura e plano diretor
Versão 0.1.0 | Proposta de produto e protótipo verificável | 17/12/2026

## Objetivo e limites
Infraestrutura local de aprendizado contínuo para programas heterogêneos. Distinguir memória (registro), recuperação (consulta), aprendizado (alteração mensurável do comportamento) e transferência (benefício demonstrado no receptor). MRC propõe padrões/hipóteses; MNEMOS recebe sinais e aprende sob avaliação. Não pressupõe acesso aos pesos de modelos proprietários. Uma API de LLM fechada pode fornecer exemplos ou avaliações, mas não se torna treinável por isso. Cada programa conserva seu armazenamento especializado e decide o que exportar. Nenhum dado privado sai automaticamente.

## Topologia
Aplicativos → SDK/adaptadores → validação de esquema/proveniência → diário de eventos → memória privada por projeto/tarefa/esquema → laboratório/candidato → avaliação histórica e recente → aprovação/rejeição → registro de versão → inferência → feedback. Em produção, autenticação e autorização no gateway; fila durável com backpressure; isolamento de treinadores; snapshots imutáveis; serviço de distribuição assinado. Studio é cliente, não autoridade de promoção. Treinamento e uso local devem funcionar sem Internet após instalar dependências. A versão inicial usa chamadas Python e SQLite, sem servidor de rede.

## Componentes e contratos
| Componente | Função | Estado 0.1 |
|---|---|---|
| Core / Learn | Ingestão, classificação binária incremental, avaliação e versões | Protótipo executado; adaptador River escrito, não executado |
| Memory | Eventos privados, separação treino/retenção/recente, proveniência | Parcial; sem busca semântica |
| Replay | Reconstrução por manifesto ordenado de eventos | Executado; não é replay neural com buffer |
| Guardian | Barreiras de regressão, mínimo de amostras, deduplicação básica | Executado; critérios iniciais heurísticos |
| Recovery | Restauração de versão aprovada | Executado em teste; falta backup/desastre e migração |
| Transfer | Cópia explícita de exemplos autorizados para mesmo esquema | Executado; sem prova de transferência positiva real |
| Observer | Avaliação progressiva, rótulo tardio, observação sem rótulo | Planejado |
| Deep | Redes neurais, Avalanche, Deep River e PEFT | Planejado |
| Drift | ADWIN, Page-Hinkley, análise de distribuição e mudança de erro | Planejado |
| Meta | Escolha de estratégia com benchmark e orçamento | Planejado |
| Compression | Reservoir estratificado, coreset, compactação e política de descarte | Planejado |
| Bridge | SDK Python inicial; REST/gRPC, .NET/JS e eventos assíncronos | Parcial |
| Studio | Quatro abas, seleção de motor, importação JSON, demonstração | Código produzido; execução gráfica não verificada |
| Benchmark | Testes unitários e dados sintéticos | Executado parcialmente |
| Federation | Flower, agregação segura, privacidade diferencial | Planejado |

## Experiência e governança
Contrato inicial: ID idempotente, projeto, tarefa, schema_id, x numérico, y binário, partição, autorização de compartilhamento, origem, instante. Contrato futuro: versão semântica do esquema e hash de transformação, unidade, dimensão, modalidade, identidade autenticada, versão do produtor, timestamp de observação/rótulo, licença, finalidade, consentimento, qualidade, referência de artefato com SHA-256, política de retenção, expiração, revogação e linhagem. Um mesmo schema_id é apenas uma convenção no protótipo; validar formalmente compatibilidade no produto. Não importar executáveis, scripts, pickle ou pesos desconhecidos. A avaliação não pode entrar no treino. Dados sintéticos e reais em espaços separados.

Memórias: episódica (eventos), procedural (receitas e parâmetros), semântica (conhecimento validado), associativa (índice vetorial derivado), erros/sucessos (resultados auditados), temporária (fila), arquivo (snapshots). O índice vetorial não é fonte de verdade. Transferência nunca significa copiar pesos entre arquiteturas arbitrárias. Escolher exemplos, embeddings compatíveis, destilação com professor autorizado ou adaptadores compatíveis. O receptor testa candidato localmente. Autorização, remoção e revalidação precedem redistribuição. Na versão inicial, o SDK confia no chamador local e não oferece isolamento de segurança entre usuários do SO.

## Estratégias
River para tabular/stream: classificação, regressão, anomalia e drift; usar predict-then-learn e tratamento de rótulos tardios. Deep River para representação incremental; Avalanche para experiência por tarefa/classe/domínio, ER, EWC, SI, GEM/A-GEM, LwF e DER. Vowpal Wabbit para bandits com feedback parcial e avaliação off-policy; não confundir recompensa observada com contrafactual. Scikit-learn partial_fit como referência comparativa. MOA como laboratório Java independente, não carregar JVM no serviço padrão. PEFT/LoRA apenas para modelos compatíveis e autorizados, com testes de segurança e retenção. Flower para colaboração entre instâncias do mesmo modelo; agregação segura não basta para impedir vazamentos, envenenamento ou incompatibilidade. ONNX Runtime para inferência portátil e treinamento em dispositivos quando suportado, não como formato universal de estado de treino.

## Validação
Protocolo de produção: divisão temporal e por grupo, registro de previsão antes da atualização, janelas recentes independentes, conjunto histórico protegido e conjunto de teste final intocado. Baselines congelado, treino conjunto de referência quando viável, SGD ingênuo, replay, métodos regulares. Medir macro-F1, balanced accuracy, AUROC/calibração quando aplicável; MAE/RMSE para regressão; matriz tarefa×tempo, esquecimento médio, backward/forward transfer, atraso de drift, falsos alertas, latências p50/p95, memória, energia quando disponível. Medir também abstenção e robustez por subgrupo. Múltiplas sementes e intervalos de confiança. Limites por tarefa aprovados pelo responsável; exemplo inicial do protótipo: pelo menos 20 exemplos e duas classes por partição, acurácia >=70% em ambas, queda histórica <=5 pontos, queda recente <=2 pontos, melhoria estrita em pelo menos uma. Não tratar esses números como critérios universais. O protótipo usa os mesmos conjuntos para decidir promoção repetidamente e não possui teste final intocado, portanto métricas são demonstração, não prova de generalização produtiva. A reconstrução de modelo repassa todos os eventos de treino a cada inferência; otimizar com snapshots verificados e cache antes de escala.

## Integração dos projetos
| Aplicação | Sinal de aprendizado | Validação proposta |
|---|---|---|
| CAIN/Autotelic/GÊNESIS | novidade, diversidade, resultados de experimentos | generalização e diversidade preservada |
| ONÍRIA | previsão e consequência observada | erro de previsão fora da amostra |
| MORFOGÊNESE/XODÓ | forma, energia, estabilidade, movimento | integridade física e adaptação |
| MRC/BIM/NERAEL/Neurobica | hipótese confirmada, correção, escolha | acerto e retenção |
| OTA/OCROTA/VOTRA/CIS | profundidade, geometria, máscaras e erros de imagem | erro métrico, IoU, comparação visual |
| PLAYER/Studio Games | material, animação, colisões e desempenho | qualidade e FPS em cenas independentes |
| ORFEU | qualidade de áudio, ajustes e resultados | métricas de áudio e avaliação humana |
| ORIGAMI | dobra, colisão e integridade geométrica | testes físicos/geométricos |
| RIP Studio | fluxo, falhas e reparos | sucesso e idempotência |
| MARKETRON | estratégia, resultado, custo | experimento controlado, sem inferir causalidade de correlação |
| ROBOFICINA/CINÉTICA | estado, ação e resultado físico | simulação e limites de segurança |
| Arquiteto Infinity | latência, custo e qualidade por agente | avaliação independente e custo por tarefa |
| Fábrica de Metacognição | eficácia de estratégia | melhoria reproduzível |
Não foram conectados esses programas nesta entrega. Os sinais acima são contratos propostos, não capacidades verificadas dos repositórios.

## Interface e identidade
Studio com Central, rede, sessões ao vivo, memórias, treinamento, drift, candidatos, transferência, histórico, recuperação, laboratório, modo aula, configurações e relatório. Protótipo Tkinter com quatro abas e tema escuro; futura interface PySide6/QML com visual vidro, grafo e acessibilidade, evitando que transparência prejudique leitura. Ícone M neural, dois anéis de retenção/transferência, quatro nós de experiências e núcleo dourado, SVG/PNG/ICO multirresolução. O ícone é original para esta entrega, sem pesquisa de marca registrada.

## Cronograma por marcos (não são promessas de prazo)
| Marco | Saída | Critério de passagem |
|---|---|---|
| 01 | estrutura, eventos, identidade | testes do núcleo |
| 02 | River e avaliação prequential | benchmark stream e rótulo tardio |
| 03 | política de memória e backup | recuperação e exclusão testadas |
| 04 | drift | mudança abrupta, gradual e recorrente |
| 05 | replay e Avalanche | matriz retenção × tarefas |
| 06 | Deep River | imagens/embeddings, orçamento GPU |
| 07 | transferência | comparar receptor com/sem fonte |
| 08 | segurança e SDK | autenticação, contratos e abuso |
| 09 | MRC e CAIN pilotos | integração real e métricas |
| 10 | SDK JS/.NET e adaptadores restantes | contrato e regressão por projeto |
| 11 | busca e memória procedural | recuperação útil e proveniência |
| 12 | metaprendizado | selecionar estratégia sem vazamento |
| 13 | PEFT e bandits | avaliação específica por modalidade |
| 14 | Studio QML | testes de usabilidade e prints reais |
| 15 | laboratório e modo aula | experimentos reproduzíveis |
| 16 | distribuição/federação opcional | testes adversariais e compatibilidade |
| 17 | capacidade | 10k, 100k, 1M eventos, medir em hardware alvo |
| 18 | segurança/observabilidade | SBOM, dependências fixadas, backups |
| 19 | Windows | instalação limpa, upgrade, desinstalação, rollback, assinatura |
| 20 | release e documentação OBase | evidências, changelog e aprovação |

## Distribuição e recursos
Hardware-alvo inicial 32 GB RAM / 12 GB VRAM. Proposta de orçamento configurável: CPU default para River, worker GPU exclusivo, RAM 8 GB inicial para serviço, VRAM 8 GB inicial para treinamento neural, fila e limites de disco. Medir antes de prometer capacidade. Inno Setup + PyInstaller para EXE único de instalação; scripts incluídos, não compilados. Dados fora da pasta de instalação; atualização futura deve usar manifesto assinado, backup transacional, migração reversível e confirmação para apagar experiência. Index da raiz só informa instalação desktop; não servir o Studio via Pages. PTSA/Protocolo Universal: consultar texto oficial integral antes de certificar; aplicar preservação, evidência, rollback e documentação, sem declarar conformidade integral. Publicação no GitHub e OBase não executadas nesta entrega. A decisão de usar SQLite e Tkinter para protótipo, classificação binária inicial e política conservadora de promoção é proposta técnica, não requisito imposto pelo solicitante.

---

## Plano mestre

# MNEMOS 0.2 — plano mestre privado

## Objetivo e fronteiras
Motor local compartilhável que aprende, retém e atualiza modelos por tarefa. MRC identifica padrões e hipóteses; MNEMOS mantém o ciclo de aquisição, avaliação e consolidação. Studio é a interface de inspeção; SDK é a biblioteca incorporável. Nenhum repositório deve ser criado ou publicado sem autorização futura.

## Camadas
- Entrada: adaptadores por domínio, validação de esquema, procedência, consentimento, ID idempotente, partição cronológica e quarentena.
- Memória: experiências originais por programa, índice associativo, artefatos externos por hash, retenção configurável; SQLite inicial, DuckDB/Parquet opcional para análise, FAISS/Qdrant opcionais.
- Aprendizado: interface por backend (classificação, regressão, previsão temporal, recompensa, redes profundas); River prioritário; SGD de referência; trabalhadores neurais isolados.
- Retenção: amostras de replay com orçamento, EWC/LwF em redes compatíveis, histórico e testes de tarefas antigas, comparação com versões congeladas.
- Validação: fluxo predizer-observar-aprender, conjunto de retenção, recente e holdout selado independente; promoção somente após critérios por domínio; relatório por classe e subgrupo, incerteza e comparação com baseline.
- Governança: modelo candidato, revisão, promoção, rollback, auditoria, backup; autorização de transferência por origem/destino/esquema; revogação e exclusão planejadas; autenticação necessária antes de exposição em rede.
- Interface: Studio local, SDK Python e adaptadores IPC/HTTP somente após autenticação e revisão de ameaças. Nenhum envio externo padrão.

## Contratos e integração
Identidade: programa/tarefa/schema_id; cada experiência traz ID, características, rótulo, partição, origem, horário, autorização. Versões futuras: unidades, modalidades, versão semântica do esquema, licença, fonte, qualidade e consentimento. Fluxo: ingerir -> validar -> candidato -> medir retenção e aprendizado -> aprovar/rejeitar -> versionar -> distribuir -> observar.

Pilotos: MRC (pontuar reconhecimento), CAIN (novidade e resultados experimentais), PLAYER/Studio Games (qualidade e desempenho de materiais), OTA/OCROTA/VOTRA (erros de geometria/profundidade), XODÓ (movimento e estabilidade), ORFEU (métricas de áudio), ORIGAMI (validade geométrica), Infinity (latência e resultados de agentes). Cada domínio define seu próprio alvo e unidades; nenhum peso universal. Interfaces reais dos programas ainda não inspecionadas nem alteradas.

## Plano de rodadas com portas de aceite
| Rodada | Entrega | Critério |
|---|---|---|
| 1 | base, identidade e núcleo | testes de ingestão e persistência |
| 2 | snapshots, recuperação, autorização, monitoramento | testes locais, restauração e alerta controlado |
| 3 | River + baseline scikit-learn | instalar e executar em ambiente limpo; comparação prequential |
| 4 | esquemas e importação atômica | contratos, deduplicação semântica e quarentena |
| 5 | ADWIN e rótulos atrasados | atraso/falso alarme em fluxo sintético e real |
| 6 | memória vetorial e replay | recuperação validada, orçamento e retenção |
| 7 | Avalanche, Deep River | matriz de tarefas, forgetting/BWT, plasticidade |
| 8 | adaptadores de projetos | pilotos autorizados, teste de integração e não regressão |
| 9 | Studio completo | 20 bancadas, acessibilidade, telas reais, modo aula |
| 10 | segurança e privacidade | controle de acesso, revogação, exclusão, backups testados |
| 11 | escala | 10k/100k/1M eventos com tempos e memória, sem extrapolar |
| 12 | instalador Windows | máquina limpa, upgrade/rollback, assinatura quando disponível |
| 13 | documentação/PTSA | auditar protocolo completo, evidências, revisão de licenças |
| 14 | eventual publicação | somente autorização explícita do usuário |

## Métricas e critérios
Acurácia, balanced accuracy, macro F1, log loss, Brier, latência p50/p95, RAM/VRAM, throughput e consumo de disco. Para aprendizado neural: matriz de desempenho por tarefa, forgetting, backward/forward transfer; para deriva: precisão dos alertas, atraso e falsos positivos. Para avaliação definitiva, holdout independente e intervalos de incerteza. Os limiares do protótipo (70% mínimo, tolerâncias 5/2 pontos) são experimentais, não SLA. Reutilizar a mesma validação repetidamente pode induzir sobreajuste; ainda falta governança de holdout selado.

## Limitações atuais
Classificação binária numérica; sem aprendizado multimodal, neural, federado ou metaprendizado. River não instalado; seu caminho usa replay. O detector de duas janelas não é ADWIN nem comprova causa de drift. Busca exata não escalável; treinamento consulta histórico inteiro, embora atualize apenas eventos novos no SGD. A transferência copia eventos autorizados, não pesos e não comprova transferência positiva. A interface local não é a versão futurista final. Não há instalador compilado, atualização automática, auditoria integral PTSA ou integração real com outros programas. Orçamento alvo inicial 32 GB RAM/12 GB VRAM, ainda não medido nessa máquina.

---

## Pesquisa ampliada

# Pesquisa tecnológica ampliada — 17/12/2026

Seleção por complementaridade, não por quantidade de bibliotecas. Fontes primárias públicas consultadas; nenhuma dependência abaixo, exceto o núcleo Python/SQLite já existente, foi incorporada nesta rodada. Verificação de licenças, versões, compatibilidade e dependências transitivas é condição para distribuição futura.

| Fonte | Contribuição | Integração proposta / verificação |
|---|---|---|
| [River — ADWIN](https://riverml.xyz/latest/api/drift/ADWIN/) | Mudanças em fluxo | Adaptador ADWIN comparado com janelas fixas; falso alarme e atraso |
| [River — validação progressiva](https://riverml.xyz/latest/api/evaluate/progressive-val-score/) | Predição antes de aprender, rótulos atrasados | Benchmark cronológico sem vazamento |
| [Avalanche](https://avalanche.continualai.org/getting-started/alpha-version) | Replay, EWC, LwF, GEM, métricas de retenção | Worker neural opcional, comparar estratégias com mesmo orçamento |
| [MOA, University of Waikato](https://moa.cms.waikato.ac.nz/details/) | Árvores adaptativas e avaliação de fluxos | Referência JVM isolada, não dependência obrigatória |
| [Livro Machine Learning for Data Streams](https://book.moa.cms.waikato.ac.nz/chapter_6.html/) | Avaliação por janelas e fluxo | Protocolo de avaliação temporal |
| [scikit-learn](https://scikit-learn.org/stable/computing/scaling_strategies.html) | Estimadores partial_fit | Baseline independente do River |
| [Vowpal Wabbit](https://vowpalwabbit.org/tutorials/contextual_bandits.html) | Bandits contextuais | Seleção de estratégias em sandbox, recompensa e propensão registradas |
| [Flower](https://flower.ai/docs/framework/) | Aprendizado federado | Fase tardia, modelos compatíveis; agregação segura e privacidade avaliadas separadamente |
| [OpenML](https://docs.openml.org/benchmark/) | Tarefas e divisões comparáveis | Benchmark local com versão e licença; nenhum resultado enviado |
| [MLflow](https://mlflow.org/docs/latest/model-registry/) | Registro e ciclo de versões | Adaptador opcional de experimentos locais |
| [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) | Governança de risco | Mapear, medir, gerir e auditar riscos; não constitui certificação |
| [Wang et al., IEEE TPAMI 2024](https://pubmed.ncbi.nlm.nih.gov/38407999/) | Estabilidade/plasticidade, generalização | Avaliar retenção e capacidade de adquirir competências distintas |
| [Dohare et al., Nature 2024](https://www.nature.com/articles/s41586-024-07711-7) | Perda de plasticidade em redes profundas | Experimento isolado com reinicialização seletiva, não ativar em produção |
| [Jiang et al., 2025](https://www.sciencedirect.com/science/article/abs/pii/S0957417425023577) | Taxonomia de métodos de aprendizado contínuo | Matriz de experimentos visual, replay e isolamento de parâmetros |

## Cruzamento e ordem de adoção
1. River + SQLite + avaliação temporal: menor custo e interface estável para dados tabulares.
2. scikit-learn + MOA: competidores independentes, sem duplicar o núcleo; medir desempenho e consumo.
3. Avalanche + PyTorch + Deep River: workers separados para visão, áudio e redes profundas. Replay e EWC como candidatos, nunca promessa de retenção completa.
4. MLflow + OpenML: rastreabilidade e comparações reproduzíveis; armazenamento local por padrão.
5. Flower + mecanismos de privacidade: somente após contratos e testes de isolamento; federar não garante privacidade.
6. Vowpal Wabbit + métricas de recompensa: aprendizado de seleção de estratégias em laboratório, não decisões irreversíveis.

Candidatos herdados para pesquisa adicional: Qdrant/FAISS (memória vetorial), DuckDB/Parquet (analítica), DVC (dados e modelos), PEFT (adaptação), ONNX Runtime (inferência), Optuna (otimização), CORe50 (visão). Não confundir recuperação de memória com treinamento de pesos, nem transferência de registros com transferência neural.

---

## Integração V3

# MNEMOS — Levantamento e plano de integração v0.3.0
17/12/2026 · Desenvolvimento privado · Nenhuma publicação ou criação de repositório.

## Decisão de arquitetura
A interface usa o padrão funcional do MLflow (experimentos, métricas, registro de modelos e comparação), Aim (exploradores e painéis), MOA (laboratório de fluxo contínuo) e Orange (organização visual de ferramentas). O front-end atual foi escrito localmente em HTML/CSS/JS, não é um fork nem contém código copiado desses quatro projetos. A implementação combina o núcleo v0.2.0, SQLite e um adaptador scikit-learn realmente testado. As bibliotecas demais são candidatos, não funcionalidades já incorporadas. Um só produto e uma só interface; bibliotecas e processos opcionais permanecem isolados, para evitar dependências incompatíveis.

## Repositórios e componentes avaliados
Prioridades: P0 núcleo; P1 próxima etapa; P2 laboratório/escala; R referência, sem dependência padrão. As licenças devem ser validadas no commit fixado e em suas dependências antes de incorporar/distribuir. Não há auditoria legal final ou lockfile de terceiros nesta rodada.

| Projeto / fonte primária | Capacidade e destino MNEMOS | Prioridade / decisão |
|---|---|---|
| [River](https://github.com/online-ml/river) | learn_one, métricas progressivas, ADWIN; Learn/Drift | P0; adaptador anterior não testado (pacote ausente) |
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) | SGDClassifier.partial_fit, comparação; Learn | P0; adaptador testado; reconstrução por manifesto, sem snapshot próprio |
| [Avalanche](https://github.com/ContinualAI/avalanche) | Replay, EWC e benchmarks; Deep/Retention | P1; worker neural PyTorch; MIT no projeto consultado |
| [Deep River](https://github.com/online-ml/deep-river) | API de streaming com PyTorch; Deep | P1; alternativa neural incremental |
| [Continual Learning Baselines](https://github.com/ContinualAI/continual-learning-baselines) | Reprodução de algoritmos; Benchmark | P1; referência experimental, não duplicar Avalanche |
| [CapyMOA](https://github.com/adaptive-machine-learning/CapyMOA) | Aprendizado em fluxos, OCL, árvores e detecção de mudanças | P1; avaliar BSD-3-Clause e dependências Java |
| [MOA](https://github.com/Waikato/moa) | Avaliação e algoritmos de streaming; Benchmark | P2; executar laboratório Java separado; revisar GPL |
| [Mammoth](https://github.com/aimagelab/mammoth) | Comparação de métodos contínuos PyTorch | P2; pesquisa, verificar licença e datasets |
| [Renate](https://github.com/awslabs/renate) | Treinamento contínuo e atualização | R; repositório arquivado, não incluir em produção |
| [Vowpal Wabbit](https://github.com/VowpalWabbit/vowpal_wabbit) | Online learning e bandits; Reward/Selection | P2; decisões com recompensa observável |
| [Evidently](https://github.com/evidentlyai/evidently) | Relatórios e monitoramento; Drift/Guardian | P1; comparar com ADWIN; Apache-2.0 no repo consultado |
| [Alibi Detect](https://github.com/SeldonIO/alibi-detect) | Drift multivariado e outliers | R/P2; descrito como source-available, não assumir licença permissiva |
| [FAISS](https://github.com/facebookresearch/faiss) | Índice local de vetores; Memory | P1; medir recall e latência, manter fallback exato |
| [Qdrant](https://github.com/qdrant/qdrant) | Banco vetorial com metadados; Memory/Transfer | P2; alternativa de escala, não obrigatório junto com FAISS |
| [DuckDB](https://github.com/duckdb/duckdb) | SQL analítico sobre históricos; Audit | P1; SQLite continua transacional |
| [MLflow](https://github.com/mlflow/mlflow) | Tracking e model registry; Versions/Laboratory | P1; referência visual principal e futura integração por API |
| [Aim](https://github.com/aimhubio/aim) | Comparação visual e exploradores; Visual | R/P2; evitar duplicar armazenamento do MLflow |
| [ClearML](https://github.com/clearml/clearml) | Experimentos e orquestração | R/P2; alternativa pesada, avaliar cada componente/licença |
| [Optuna](https://github.com/optuna/optuna) | Otimização de hiperparâmetros | P2; nunca otimizar no conjunto final cego |
| [Flower](https://github.com/flwrlabs/flower) | Aprendizado federado | P2; somente modelos compatíveis e dados autorizados |
| [Apache ECharts](https://github.com/apache/echarts) | Gráficos interativos | P1; Apache-2.0 e avisos de subcomponentes |
| [Dash Cytoscape](https://github.com/plotly/dash-cytoscape) | Grafo cognitivo / workflow | P2; MIT indicado, alternativa a Cytoscape.js direto |
| [Plotly.js](https://github.com/plotly/plotly.js) | Gráficos científicos | R; alternativa a ECharts, não carregar ambos por padrão |
| [Grafana](https://github.com/grafana/grafana) | Painéis e observabilidade | R; AGPL-3.0 com exceções específicas; não copiar código por padrão |

## Distribuição, programas e fontes fora do GitHub
Alguns possuem também repositório GitHub, mas a origem/documentação/download abaixo é independente. Dados e referências não são motores executáveis.

| Fonte | Aproveitamento |
|---|---|
| [MOA — Universidade de Waikato](https://moa.cms.waikato.ac.nz/getting-started/) | ZIP e GUI/CLI de experimentos; benchmark Java |
| [WEKA — SourceForge](https://sourceforge.net/projects/weka/) | Programa Windows de análise, visualização e baselines; GPL a revisar |
| [Orange Data Mining](https://orangedatamining.com/) | Programa visual com widgets e workflows; referência de interação, não copiar código sem licença |
| [R stream — CRAN](https://cran.r-project.org/web/packages/stream/) | Agrupamento em fluxos e geradores; laboratório R isolado |
| [CapyMOA — PyPI](https://pypi.org/project/capymoa/) | Distribuição Python de algoritmos de fluxo |
| [River — documentação](https://riverml.xyz/) | Interfaces e validação progressiva |
| [MLflow — documentação](https://mlflow.org/docs/latest/ml/tracking/) | UI, métricas, parâmetros, artefatos e comparações |
| [OpenML](https://docs.openml.org/benchmark/) | Conjuntos padronizados; confirmar licenças por dataset |
| [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) | Governança e risco; referência anterior, não biblioteca |
| [Nature: loss of plasticity](https://www.nature.com/articles/s41586-024-07711-7) | Pesquisa anterior de plasticidade; hipóteses experimentais, não garantia |

## Cruzamento concreto e ordem
1. Núcleo: SQLite + adaptadores SGD/scikit-learn/River. Protocolo por tarefa, esquema, versão e procedência. River permanece P0 bloqueado nesta máquina.
2. Validação: River ADWIN + Evidently (dados e erro separados) + MOA/CapyMOA para benchmark; não promover automaticamente em alerta.
3. Neural: PyTorch + Avalanche + Deep River (workers e ambientes separados); Mammoth apenas para comparar estratégias de replay e regularização.
4. Memória: SQLite para origem e permissão, FAISS para busca local e DuckDB para consultas; Qdrant apenas se escala/concorrência justificar.
5. Registro: MLflow API para experimentos e artefatos; manifesto assinado e recuperação local. Aim como referência de visualização.
6. UI: padrões MLflow/Aim + laboratório MOA/Orange; ECharts/Cytoscape opcional; interface original e paleta MNEMOS.
7. Cooperação: passaporte de conhecimento, autorização, validação no receptor e somente então promoção; Flower opcional, não confundir transferência de registros com aprendizado federado.

## Requisitos de aceitação e PTSA
- Cada adaptador deve declarar operações, formatos, licenças, hardware, versões fixas e capacidade de persistir/reconstituir o estado. A versão atual não contém esse manifesto completo.
- Conjuntos de treinamento, validação e teste cego independentes por origem/tempo; medir acurácia balanceada, F1, calibração, retenção e tempo, não apenas acurácia. No protótipo só existe teste de duplicidade exata e precisão binária; repetição do mesmo conjunto pode causar sobreajuste.
- Transferência: cópia autorizada não significa melhoria; comparar receptor com e sem transferência, medir regressão por tarefa, revogar futuros acessos e documentar política de exclusão.
- Stress: 10 mil/100 mil/1 milhão, RAM/GPU/latência, falhas de disco, concorrência, restauração após corrupção. Não realizados na v0.3.0.
- Segurança: proteger segredos, validar importações atomicamente, quotas, isolamento de workers, inventário de dependências/SBOM; restrição loopback e token local já implementados, não equivalem a autenticação multiusuário.
- Windows: instalador EXE, ícone ICO e atualização controlada; build e testes em máquina limpa ainda pendentes. Preservar v0.2.0 e v0.1.0. Nenhuma publicação até autorização.

## Interface e próximos incrementos
11 bancadas funcionais iniciais: Central, Experiências, Aprendizado, Memória, Retenção, Mudanças, Versões, Transferência, Auditoria, Fluxograma e Configurações. Próximas: editor visual de pipelines, fila de treinamento e cancelamento, gráfico temporal real, comparação multicritério, modo aula, passaporte e quarentena, biblioteca neural e integração-piloto MRC/CAIN. A rede da Central é conceitual e não mostra programas conectados. Capturas são renderizações do HTML/CSS/JS real com respostas reais da API gravadas; a navegação direta no Chromium gerenciado foi bloqueada. Testes de API foram executados separadamente.

---

## Rodada V4

# Rodada 04 | Governança e retenção experimental

- Passaporte de conhecimento: campos, unidades, limites, significado dos rótulos e licença declarada. Contrato imutável por escopo; hash SHA-256; verifica dados legados; não comprova origem/licença legal.
- Importação atômica: transação SQLite única, reverte lote inteiro em conflito; até 5000 registros, 2 MB por solicitação HTTP.
- Transferência: autorização e contratos idênticos; não é teste de transferência positiva. Experiências importadas não podem ser reexportadas por padrão.
- Replay: compara histórico completo, somente a metade mais recente e metade recente com amostra determinística do histórico. Usa ordem de chegada e avaliações existentes; não altera modelo ativo. Não é Avalanche nem EWC.
- ADWIN: adaptador opcional, aplica update(error) e verifica drift_detected conforme https://github.com/online-ml/river/blob/main/river/drift/adwin.py. Dependência River não disponível no ambiente (tentativa de instalação falhou). O detector de janelas permanece disponível.
- UI: 13 abas; capturas offline do código real com dados de API, não prova de funcionamento visual integral no Windows.
- Próxima prioridade: obter River e testar ADWIN; retenção neural com Avalanche, testes cegos, quarentena e validação de transferência no receptor. Integrar serviços pesados somente mediante validação de licenças e dependências.

Experimento capturado: 700 registros sintéticos, mais 100 observações deliberadamente alteradas (50 rótulos corretos e 50 invertidos). Não generalizar os resultados. Nenhuma publicação externa.


---

# Rodada 05 — Quarentena e recuperação normalizada

- Quarentena manual: registros suspeitos ficam em tabela separada e não entram no treino até aprovação explícita; rejeição é registrada; IDs reservados e escopo validado. Não é detecção automática nem autenticação multiusuário. Uma aprovação não garante correção do rótulo e não compartilha o registro.
- Busca normalizada: distância RMS por intervalo do passaporte, exata em memória; sem FAISS e sem embeddings. Escopo e contrato obrigatórios. Busca antiga preservada.
- Studio local: nova aba Quarentena cognitiva (14 abas no código), botão de busca normalizada, correção da mensagem de importação atômica. API local com novas ações. Sem nova captura visual nesta rodada.
- Testes do pacote local: 18 aprovados, 2 ignorados por ausência de River. API de quarentena testada. Instalador Windows ainda não compilado, PTSA integral não certificado.
- Próximo: River/ADWIN, avaliação cega de transferência positiva, detecção automática de experiências suspeitas, Avalanche e instalador.


## Publicação no GitHub

- Repositório existente reaproveitado, sem duplicação.
- Núcleo, SDK, interface, API local, ícone SVG e fluxograma publicados.
- Commit do Studio: https://github.com/douglascorreacavasso/MNEMOS-Motor-de-Aprendizado-Cont-nuo/commit/afed2b1f3448fee3ff3838ae1050ede55d1bfb8e
- Os testes locais da versão 0.5.0 não constituem execução da CI remota. O instalador EXE/MSI, River/ADWIN, validação em Windows e integrações neurais continuam pendentes.
