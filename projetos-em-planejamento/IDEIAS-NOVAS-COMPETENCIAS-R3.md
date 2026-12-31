# R3 — contratos técnicos e critérios dos 25 títulos adicionais

Estado: especificação arquitetônica, não código em produção. As 18 equivalências diretas continuam cobertas pela R2. As assinaturas abaixo são propostas de interface, não funções já instaladas. Prefixos de IDs são namespaces sugeridos; resolver pelo registro real antes de criar. Reutilizar primeiro (R); M condicional significa somente extrair motor caso prova de lacuna, testes independentes e reutilização mostrem vantagem. Nenhum programa novo é autorizado por esta folha.

## Contrato comum
- Entrada: `Request{request_id, project_id, capability_id, schema_version, inputs, source_refs[], scope, limits}`; saída `Receipt{request_id,status,outputs[],source_hashes[],metrics[],warnings[],next_step}`. Status: missing, blocked, simulated, tested, applied, verified; não confundir.
- Objetos versionados e referências com hash, licença/permissão, unidade, período de validade e indicação observado/derivado/hipótese. Dado indisponível fica desconhecido.
- Toda proposta passa por inventário, contrato registrado, fixture sintética, baseline, teste independente, revisão/scope e apenas então adoção. Sem geração fictícia de evidência, sem executar código arbitrário nem operar equipamentos. Quotas de RAM/CPU/disco/tempo, seeds, checkpoint e cancelamento; acesso mínimo.
- Interfaces: painel nativo existente com entrada, visualização, comparação, evidência e ação autorizada; sem nova janela/programa por título. Provas abaixo são gates de aceitação propostos, não resultados obtidos.

## P07 — PROFDIGITAL (distinta; R)
- Entrada `LessonDraft{objective,audience,authorized_assets[],segments[],captions,assessment}`; saída roteiro, segmentos, rubrica, timeline e export manifest. `compose_lesson(draft, assets, limits)` ordena objetivos→demonstração→prática→verificação; marca lacunas e valida acesso.
- RIP Modo Aula/QUÍRON: editor roteiro e timeline, prévia autorizada de VISAMOVI/OTA/OLHO, narração só material/voz autorizados; FOTON/ORFEU/VID&A podem fornecer recursos com contrato.
- G3, P1 independente de G4. Testar segmentos fora de ordem, material sem autorização, legendas vazias e cancelamento; 100% dos objetivos mapeados, zero exportações não autorizadas, exportação reimportável. Baseline roteiro manual e tempo de revisão.

## P20 — LACUNA (consolidação; R)
- `Requirement{capability,input_schema,output_schema,minimum_version,evidence_required}`; `find_gaps(requirements,registry,receipts)` compara capacidade, versão e evidência; devolve verified/missing/incompatible/unknown/blocked com motivo e dependências.
- C01/I07/A17, G1 P0. Tela registro do RIP/BIM, consulta ao FOTRIZ; sem segundo catálogo. Nunca interpretar ausência nominal como inexistência.
- Fixtures: versão incompatível, registro duplicado, recibo expirado, catálogo indisponível; 100% conflitos explícitos, zero capacidades inventadas. Baseline busca textual.

## P21 — ARQUÉ (distinta; R/M)
- `Concept{definition,domain,unit,invariants,source,version,confidence}`; `map_concepts(source,target,declared_transform)` constrói grafo de conceitos, procura candidatos por tipo e invariantes, testa exemplos e contraexemplos, produz equivalence/analogy/reject/unknown.
- HEUREKA/MRC/SUTIL/CAIN/MNEMOS; painel de hipóteses com explicação das analogias, fontes e falhas; C05/P40 consomem contrato sem motor duplicado. G2 P0.
- Dados sintéticos: conversão Celsius↔Kelvin, nomes iguais com unidades incompatíveis, generalização falsa de domínio. Gate zero equivalências inválidas, preservação dimensional e rastreio de contraexemplos; medir ganho vs palavras-chave.

## P22 — PROMETEU (consolidação; R)
- `CapabilityProposal{gap,alternatives[],contract,cost,tests,scope}`; `plan_tool(gap,registry)`: provar necessidade, consultar alternativas, escolher reuso ou propor candidato isolado, especificar testes A/B e comparecer à revisão.
- CAIN/MOTRIZ/RIP/FOTRIZ A17 + P20; G1 P0. Mesa Melhorias mostra lacuna e candidatos; não instala, executa desconhecidos nem cria app por conta.
- Testar duplicata de motor, teste regressivo, escopo negado, custo estourado; zero promoções sem recibo, proposta registra baseline, plano de reversão e prova.

## P23 — ÍTACA (consolidação; R)
- `Milestone{id,goal,depends_on,criteria,deadline,state}`; `plan_milestones(goal,ledger)` ordena DAG, detecta ciclos, atualiza apenas via evento/recibo, agendamento nativo com lease/cancelamento; consulta sem mudar objetivo.
- I07/C03/RIP, G1 P0; visão de trilha com decisões, retrospectiva, impedimentos e próximos passos. Não duplicar a fila.
- Fixtures: dependência circular, dois workers, revisão de meta, recibo fora de ordem. Gate idempotência, zero conclusão antes da evidência, estado retomável, comparação com fila manual.

## P24 — JANUS causal (distinta; R/M)
- ID proposto `research.causal-study`, não substituir JANUS de comparação UI. `Study{variables,assumptions,groups,intervention,seed,outcomes}`; `estimate_contrast(study,observations)` valida grupos e identificabilidade declarada, calcula contraste e intervalo por reamostragem/repetições; acusa confundimento e ausência de causalidade.
- HEUREKA/MRC/ONÍRIA/MNEMOS/ATLAS; G2 P0; oficina de experimentos sintéticos, gráficos de distribuição, premissas e controles. Nenhuma intervenção física ou humana.
- Fixtures: A/B com efeito conhecido, variável confundidora, grupos vazios, troca de seed; recuperar efeito sintético dentro do intervalo esperado, não chamar correlação de efeito, baseline comparação bruta.

## P25 — QUÍRON (distinta; R/M)
- `LearnerState{skills[],evidence,attempts,consent,revision}`; `choose_exercise(state,catalog,limits)` seleciona por pré-requisitos, erro/dificuldade, diversidade e revisão espaçada; `evaluate_attempt` mede domínio e calibra confiança sem inferir capacidade clínica.
- MNEMOS/METACOG/CAIN, G3 P1; RIP Modo Aula exibe plano, feedback, tentativa e opção de pausa. Integra P07/P33/P39. Separar treino e teste por conteúdo/identidade.
- Simular perfis e erros, pré-requisito ausente, retirada de consentimento. Gate ausência de vazamento/feedback sem prova; transferência e taxa de acerto em tarefa inédita contra sequência fixa; abster com evidência insuficiente.

## P26 — SINERGIA (distinta; R/M)
- `FactorialDataset{factors,levels,outcome,replicates,seed,units}`; `interaction_effect(data)` valida cobertura, estimativa y11−y10−y01+y00 em desenho 2×2, intervalos e múltiplos contrastes com correção.
- HEUREKA/MRC/JANUS/ACASO, G2 P0; formulário de fatores e comparação de hipóteses em dados sintéticos benignos. Sem experimentos perigosos.
- Fixtures: efeitos aditivos (interação 0), efeito positivo/negativo injetado, grupo ausente e unidade inconsistente. Gate distinguir efeito principal/interação, intervalo cobrindo valor conhecido, não certificar efeito sem repetição.

## P27 — ESPECTRO (distinta; R/M)
- `Signal{samples,rate_hz,unit,axis,timestamps,source,quality}`; `spectrum(signal,window,bands)` valida amostragem, janela e Nyquist, calcula representação FFT/potência e qualidade; `compare_bands` compara medidas da mesma unidade, com limites e ausência declarados.
- ORFEU/MRC/SUTIL/MATERIA/METRON, G4 P1; painel passivo de tempo/frequência, seleção de série e validação. Somente dados sintéticos/autorizados offline; sem emissão, comunicação ou controle físico.
- Fixtures: seno/ruído sintético, janela curta, NaN, taxa inválida, aliasing; erro de pico limitado à resolução Δf, não validar medida fora da banda, memória limitada; baseline visual manual.

## P28 — METRON metrologia (distinta; R/M)
- Não substituir MÉTRON normalizador. `Measure{value,unit,uncertainty,method,instrument_ref,calibration_ref,time,validity}`; `compare_measures(a,b,conversion)` verifica dimensão, validade temporal, propagação documentada de incerteza, conflito e resultado inconclusivo.
- G4 P1, G2 AXIOMA e C04; painel de registros instrumentais e fontes (simulados/autorizados). Não emitir selo ou certificado metrológico.
- Fixtures: conversões reversíveis, tolerâncias, calibração expirando, registro ausente e erros correlacionados sem covariância. Gate 100% incompatibilidades detectadas, não reportar precisão que dados não sustentam; benchmark aritmético de referência.

## P29 — AXIOMA (distinta; R)
- `FactModel{id,value_or_expression,units,conditions,domain,source,provenance,validity,version}`; `resolve_fact(id,context,catalog)` retorna variantes válidas e justificativa, mantém conflito e desconhecido, nunca escolhe constante sem condições.
- Pesquisador/HEUREKA/Fábrica de Fórmulas/MÉTRON, G2 P0. Tela de versões e fontes; C05 e ARQUÉ consomem. Sem armazenar corpus protegido integral.
- Testar versão desatualizada, duas fontes discordantes, unidade ausente, condição incompatível. Gate referências resolvíveis, zero substituição silenciosa, conversões verificadas; baseline tabela fixa.

## P30 — MIRAGEM (distinta; R)
- `PerceptionStudy{abstract_stimulus,features,reported_observation,context,consent,source}`; `summarize_observations(study)` separa característica digital, relato e hipótese; registra incerteza e viés, sem diagnóstico.
- ÍRIS/FOTON/PLAYER, G4 P2; painel somente estudo passivo de materiais sintéticos/públicos/anônimos. Não induzir experiências, neuroestimulação ou alegar efeito clínico; C07 continua QA de interface, finalidade diferente.
- Fixtures: padrões geométricos benignos, relatos sintéticos contraditórios e consentimento faltante; zero inferências causais de relato isolado, sem manipulação de participantes; validar distinção feature/relato/hipótese.

## P31 — NEUROSCAN (distinta; R/M)
- `OfflineSignalRecord{channel_names,sampling_rate,annotations,session_group,permission,quality}`; `validate_offline(record)` checa metadados, amostragem, saturação, ausências/segmentos e qualidade, devolve máscara e estatísticas; não classifica doenças nem emite estímulos.
- G4 P2 MRC/SUTIL/HEUREKA/ESPECTRO, painel offline só dados sintéticos/autorizados e sem identificação. Particionar por sessão/pessoa quando apropriado; não inferir dados não medidos.
- Fixtures: taxas inválidas/canais ausentes, autorização negada, artefatos de sensor sintéticos, vazamento de grupo. Gate rejeição integral de registros inválidos, grupos independentes, erro de qualidade vs máscara conhecida; sem diagnóstico.

## P32 — TÁTIL (distinta; R/M)
- `SensorFrame{channel,time,unit,quality,measured_value,source}`; `align_frames(frames,clock,limit)` sincroniza dados passivos, marca dropouts e realiza replay virtual com interpolação declarada; não confunde preenchimento interpolado com medida.
- ROBOFICINA/PLAYER/PRÁXIS/CINÉTICA/METRON, G4 P1; tela timeline de simulação civil; zero comandos de atuação, sem projeto de hardware perigoso.
- Fixtures: timestamps repetidos, atraso, unidades erradas, perda de frame e buffer cheio. Gate erro de alinhamento dentro do limite declarado, lacunas visíveis, sem leituras inventadas; RAM limitada e replay reproduzível.

## P33 — OFÍCIO habilidades (distinta; R/M)
- `Demonstration{skill,authorized_media,steps[],observations[],hazards,practice_rubric}`; `extract_skill_sequence(demo)` ordena etapas observáveis, separa inferências, gera guia e prática virtual civil, valida autoria e proveniência.
- OTA/VOTRA/VISAMOVI/PRÁXIS/ARTESÃO/QUÍRON, G3 P1; ficha de aula e etapa com revisão humana. Não é OFÍCIO DE DADOS (receitas tabulares). Não fornece controle físico ou procedimento perigoso.
- Fixtures de dobradura/manualidade benigna: etapa ausente, mídia sem permissão, ordem trocada, simulação incompleta. Gate rastreabilidade 100% das etapas publicadas; desempenho em tarefa inédita contra checklist fixo, abstenção quando faltam dados.

## P34 — Anatomia industrial (consolidação; R)
- `PartEvidence{part_id,parent,observed_geometry,material_hypothesis,visibility,source,rights}`; `inventory_parts(evidence)` monta árvore de itens civis, valida IDs, separa visível/oculto/não confirmado; exporta ficha e revisão.
- I05/A06/C06 G5 P2; ROBOFICINA/Mesa3D/SCAN3D/MIMESIS/HEFESTO/DÉDALO/MATERIA. Não reconstruir sistemas perigosos, especificações não observadas nem afirmar fabricação testada.
- Fixtures: peça repetida, oclusão, fonte sem licença, árvore circular; zero material/medida inventados, consistência de contagem, comparação à inspeção documental manual.

## P35 — GARIMPEIRO (distinta; R/M)
- `FeedbackCorpus{authorized_records,segments,consent,collection_bias}`; `cluster_needs(corpus)` normaliza/deduplica relatos, agrupa necessidades com evidência, separa opinião de fato, qualifica frequência e incerteza. Não é GARIMPO de HTML.
- MERCÚRIO/MARKETRON/MRC/Pesquisador, G6 P1; painel de hipóteses comerciais com fontes e vieses; corpus fictício/permitido, não divulgar dados pessoais.
- Fixtures: spam duplicado, amostra enviesada, opinião contraditória, ausência de origem; gate sem contagens duplicadas e agrupamento auditável; precisão/recall vs rótulos sintéticos e baseline tópicos por palavra.

## P36 — ALQUIMISTA (consolidação; R)
- `PrototypeBrief{need,requirements,assumptions,cost_model,assets,rights}`; `compare_prototypes(brief,alternatives)` pontua requisitos/custo declarados, explicita incerteza e dependências, devolve versões digitais revisáveis.
- P22/P35/A09/I05 G5/G6 P2, Oficinas existentes/CAIN/FOTON/MERCÚRIO. Não certifica produto, fabrica, vende nem atua fisicamente.
- Fixtures: requisito contraditório, custo ausente, asset não autorizado e mudança de versão. Gate zero promessa sem prova, alternativas comparáveis e reversíveis, baseline escolha manual.

## P37 — ARENA (distinta; R)
- `Scenario{fictitious_capital,as_of_series,costs,policy,seed}`; `simulate_policy(scenario,declared_policy)` executa estratégia declarada em dados sintéticos ou retrospectivos já autorizados, sem informação futura; registra drawdown, custos e comparação a baseline.
- PREGÃO/BOLSA modo didático simulado, G6 P1; sem ordem, conta real, recomendação financeira ou promessa. I01 trata finanças pessoais, não simulação.
- Fixtures: mercado fictício lateral/tendência/queda, custos nulos/positivos, dados futuros, série incompleta. Gate barreira temporal, saldo fictício reconciliado, resultados reproduzíveis, zero conexão a corretora; comparar buy-and-hold fictício e políticas simples.

## P38 — ECONOMISTA (distinta; R)
- `EconomicSeries{observations,units,release_date,revision,source,uncertainty}`; `compare_periods(series,as_of,window)` harmoniza unidades, marca revisão e falta, resume períodos e associações, não afirma causalidade sem P24.
- MRC/Pesquisador/MARKETRON G6 P1; linha temporal retrospectiva com fontes, validação temporal e comparação explícita. Sem conselhos de investimento ou garantias.
- Fixtures: mudança de base/preço, revisão posterior, calendário irregular e dados faltantes; gate sem olhar futuro, unidades consistentes, rastreabilidade completa, medidas de erro vs referência sintética.

## P39 — Professor de Bolsa (consolidação; R)
- `LessonScenario{objective,fictitious_market,as_of,risks,rubric}`; `explain_scenario(scenario,attempt)` usa P07/P25 para explicar pressupostos, erros, risco e incerteza do P37, sem recomendação real.
- G3/G6 P1, modo aula PREGÃO/BOLSA e RIP. Não replicar plataforma de negociação.
- Fixtures: aluno ignora custo, confunde correlação e lucro garantido, usa futuro; gate feedback de risco correto, nenhum pedido real ou recomendação, teste de transferência com cenário fictício novo.

## P40 — Tradutor universal de domínios (consolidação; R/M)
- `Mapping{source_schema,target_schema,units,invariants,loss,authorization,version}`; `transform_with_proof(mapping,data)` valida esquema/dimensão, aplica adaptador declarado, testa invariantes/round-trip quando aplicável, explicita perdas ou recusa.
- C05/A07/P21/PROTEU/OFÍCIO DE DADOS/POLIFILTRO/FOTRIZ, G7 P0. Registro de adaptadores, não tradutor universal automático. Sem reproduzir material protegido nem equivalência física indevida.
- Fixtures: transformação exata, aproximação com perda, campo desconhecido, unidade incompatível; gate zero adaptação silenciosa, regressão round-trip e prova de perdas; baseline scripts manuais.

## P41 — INCUBADORA (consolidação; R)
- `IdeaRecord{goal,prerequisites,blocked_by,review_trigger,owner,state}`; `reevaluate_idea(record,capability_events)` recalcula satisfação de dependências, gera proposta de reavaliação; não ativa automaticamente nem troca objetivo.
- P20/P23/I07/C01 G1 P0; registro e fila BIM/RIP, com histórico revisável.
- Fixtures: pré-requisito parcial, eventos repetidos, autorização revogada, reabertura; gate idempotência, zero autoexecução, histórico preservado, tempo de retomada vs acompanhamento manual.

## P42 — ACASO (distinta; R)
- `ExperimentLog{primary_metrics,secondary_metrics,trials,seed,split,provenance}`; `discover_secondary(log,registry)` distingue hipóteses pré-registradas e exploratórias, controla múltiplas comparações, exige replication em amostra separada; sinaliza achado sem prova.
- HEUREKA/MRC/SUTIL/CAIN/MNEMOS/JANUS/ECO/VEREDITO/KAIROS, G2 P0. Painel de hipóteses exploratórias e replicação; não promover coincidência.
- Fixtures: muitos sinais nulos, padrão real injetado, vazamento de split, seleção pós-hoc; gate taxa de falsos achados dentro do nível declarado e confirmação independente; comparar busca sem correção.

## P43 — CIVILIZAÇÃO (consolidação; R)
- `PortfolioNode{program,capability,goal,depends_on,evidence,status}`; `portfolio_view(registry,ledger,scope)` consulta grafo, detecta dependências, expõe proveniência e lacunas, não transforma sugestão em execução.
- BIM/C01/C04/I07, G1 P0; visão consultiva dos programas e recursos; sem segundo gerenciador, sem dados/exclusões de NERAEL.
- Fixtures: referência órfã, capacidade duplicada, dependências circular/negada e recibo antigo; gate zero status inferido sem evidência, separação por projeto e escopo, consulta determinística.

## Sequência e critérios comuns
P0 G1/G7 e G2 em paralelo: resolver registro/ledger nativos, contratos, fixtures e verificação de evidência. P1 G3, G4 passivo e G6 fictício após contrato: trabalhos independentes com dependências explícitas, sem nova instalação. P2 G5 e estudos sensíveis G4: revisão, origem/escopo, fixtures; nenhuma promessa física ou clínica. Usar a tabela de R3 para deduplicar e as fichas R2 para preservar a intenção das 24 ideias. Só publicar motor novo após comparação reproduzível, integração opt-in, documentação, autorização e reversão.
