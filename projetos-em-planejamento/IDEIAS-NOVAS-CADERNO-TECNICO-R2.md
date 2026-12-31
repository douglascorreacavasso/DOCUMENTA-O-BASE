# Caderno técnico R2 — projetos futuros, lógica, módulos e prova

**Estado:** extensão da documentação R1 (24 ideias). Cada ficha especifica contratos e desenho de código, não implementação ou homologação. A única implementação desta revisão é o protótipo de **simulação R0 FOTRIZ**, isolado e testado, não ligado a motores reais. Preservar R1, arquivos originais, projetos, perfis, licenças e a fila de desenvolvimento. Não criar novo executável sem prova de lacuna. As sugestões futuras não autorizam execução, instalação, acesso, publicação de conteúdo privado ou promoção.

## 0. Reconciliação e método
A versão privada TXT e o Word de 27/12 foram localizados e conferidos somente leitura; o Word tem 43 títulos P01–P43 e centenas de referências visuais. R1 Git tem 24 entradas (23 anteriores + FOTRIZ), com correspondência nominal direta em 18 títulos do Word. Há 25 títulos do Word fora dessa seleção R1 e 6 entradas R1 sem título correspondente naquele Word anterior; equivalência por nome não prova equivalência em código. Esta R2 completa o **detalhamento técnico das 24 entradas R1**, não declara finalizado o conjunto privado de 43 títulos. O caderno Word, TXT, SINAPSE separado e os três Markdown R1 permanecem intactos. A próxima conciliação dos títulos restantes deverá checar se já viraram motores/competências antes de ampliar a lista. Nenhum dado privado ou imagem original é reproduzido neste pacote público.

**Legenda:** R = reaproveitar/adaptar programa ou motor existente; M = motor novo somente se lacuna comprovada; P = novo programa condicional, não aprovado por existir ideia. Prioridades P0/P1/P2 são da fila futura após liberação; P0 são blocos que desbloqueiam várias ideias, não uma ordem para interromper projetos atuais. Status de motor publicado ≠ instalado/testado no consumidor. As candidatas NEURONA, POLIFILTRO, NEXO, OFÍCIO, FAVO e VIGIA têm provas sintéticas em revisão; não presumir disponibilidade real. Contratos finais devem pinçar versão, source SHA, prova e autorização via MOTRIZ/RIP. Não converter a lista em 24 programas.

**Padrão de código:** módulo domínio puro; adaptador de I/O com allowlist; view/controller desktop existente; armazenamento por projeto/cliente, com migração reversível; API versionada tipada. Em cada etapa, immutable input hash, output schema, erros legíveis, confere versão, recebe autorização explícita para efeitos. Fixture de controle e contraexemplo, baseline, comparação de desempenho e registro da divergência. Resultados de desenho não equivalem a segurança, qualidade clínica/legal ou fabricação.

## 1. Fichas de execução detalhada

### I01 · FINANCEIRO
**R/P1:** módulo de finanças local, não outro consolidado de investimentos; integrar regras/receitas/fórmulas e evitar base financeira duplicada. Três telas atuais preservadas.
- Contratos: `Movement(id,account,currency,date,amount_minor,kind,source_sha,review)`; `Rule(id,priority,condition,category,valid_from)`; `Ledger(total_by_month,unresolved,receipt)`. Inteiros em unidade monetária mínima, moeda explícita; conversão depende de taxa e data fornecidas e revisadas, não float.
- Código planejado: `ledger.normalize(raw)->Movement|Review`, `rules.match(movement,snapshot)->Decision`, `ledger.append(movement,expected_revision)->Receipt`, `report.group(month,currency)->Summary`. Chave dedup (source_sha, record_id), estorno referencia o evento, nunca sobrescrever. Ordem: validar campos → deduplicar → escolher regra de prioridade sem empate oculto → append em transação → agregar por moeda.
- Persistência SQLite por usuário, exportação local revisada. Versionar regra; resultados antigos continuam associados à versão usada. No painel, edição abre evento corretivo, não altera histórico.
- Paralelo: normalização e motor de regras/fixtures independentes; UI somente após contrato; exportador após ledger. Depende do registro de capacidades e das Fábricas.
- Aceite sintético: 100 lançamentos, duplicados, estornos, meses, moedas distintas; soma de centavos igual ao oráculo, zero dupla contagem, revisão ao faltar taxa. Sem movimentar dinheiro ou aconselhar investimento.

### I02 · IMPOSTOS
**R/P1:** extensão do FINANCEIRO, não sistema fiscal autônomo. Fontes oficiais e exercício devem ser confirmados a cada execução.
- Contrato `LegalRule(id,exercicio,vigencia,condicao_ast,source_url,source_sha,review_status)`; `Facts(exercicio,campos,origem)`; saída ternária `sim|não|indeterminado`, campos faltantes e citações.
- Código `rules.select(year,date,verified_sources)`, `eval_predicate(ast,facts)` por operadores fechados (and/or/comparação), `explain(result,rule_ref)`, `draft.form(facts,review)`. Se regra desatualizada, contraditória, sem fonte/exercício ou fatos insuficientes, recusar cálculo; sem preencher número por inferência.
- Módulos fonte, parser revisável, indexador, avaliador, relatório; regras fiscais não são codificadas a partir de exemplos genéricos. Exibição do rascunho e botão de cópia local autorizado; nunca submeter declaração sozinho.
- Paralelo: estrutura AST e fixtures de mudança de versão; revisão de fontes em frente independente; integração com I01 depois do ledger. Fábricas de Regras e Pesquisador.
- Aceite 30 fixtures fictícias com regras sintéticas sem percentuais reais, limites e datas, revisão ao faltar campo, nenhuma resposta conclusiva com regra não verificada. Nenhuma homologação fiscal.

### I03 · VISAMOVI
**R/M condicional/P1:** competência de gesto no ecossistema ÍRIS/OTA/VOTRA; classificador/normalizador pode ser motor se ausente. Não fazer biometria de identidade.
- Contrato `PoseFrame(ts,keypoints[[x,y,confidence]],session_id,consent)`; `GestureTemplate(label,frames,version)`; `GestureEvent(label,confidence,margin,abstain,evidence)`.
- Código `normalize(frames,anchor,scale)` translada e escala sem inventar pontos ocultos; `segment(seq,hold_frames)` detecta janela e pausa; `dtw_distance(template,query,max_window)` ou NEURONA/NEXO após prova; `resolve_binding(event,scope)` só encontra comando registrado, não executa por gestos.
- Persistir features consentidas por sessão, evitar vídeo bruto; classe desconhecida/oclusão/time warp → abstenção. Eventos com debounce e cooldown; ações sensíveis requerem confirmação do host.
- Paralelo: normalização e avaliação por sessões, UI de mapa de gestos; adaptador capturador só após revisão. Depende de contrato de percepção e MÃOS para ações.
- Aceite: grupos por sessão, confusões, falso disparo em repouso, p95 latência; meta inicial precisão ≥0,95 nos eventos aceitos e taxa de falsa ação zero no fixture; recall e abstenção publicados. Não generalizar população.

### I04 · OLHO DE DEUS
**R/P2:** mesa de observação autorizada, não capturador irrestrito. Reutilizar OTA/OCROTA e evidência RIP. Dois painéis e botão flutuante do original.
- Contrato `Observation(session,target_id,platform,scope,ts,redacted_tree,frame_ref,evidence_sha)`. Scope confirmado pelo host; sem credenciais, conteúdo privado, logs de rede de terceiros ou captura fora da janela escolhida.
- Código `provider.describe_target(id)`, `session.guard(focus,grant)`, `redact(tree,policy)` aplica exclusões a campos sensíveis antes de persistir, `timeline.correlate(event_ids)`, `export_bundle(redacted,scope)`. Se foco muda, autorização expira ou redator não consegue confirmar segurança, interromper.
- Estrutura pacote local (árvore sanitizada, referências de frames autorizados, eventos mínimos, fluxograma derivado) sem coletar segredos. Sem captura contínua por padrão; Android/browser/PC exigem permissões próprias.
- Paralelo: modelo dos eventos, sanitizador e diagramador desenvolvidos em fixtures; provider específico só após aprovação. Depende de A13/MÃOS e registro de capacidades.
- Aceite: 30 interfaces sintéticas, troca de foco, campo secreto, falta de acesso; zero dado secreto exportado, zero observação fora do alvo, relatório explícito de lacunas.

### I05 · ECONSTRUTOR
**R/P2:** mesa CAD/eletrônica de uso civil, base ROBOFICINA/Mesa3D; integração de contratos, não fábrica de hardware. Revisão profissional para circuito real e segurança.
- Contrato `CivilAssembly(part_ids,units,geometry_refs,bom_refs,license,component_limits,source_sha)`; `CheckResult(rule_id,pass|fail|unknown,evidence_ref)`.
- Código `normalize_units(model)`, `check_bom_references(parts,bom)`, `validate_geometry(assembly)`, `request_native_check(provider,contract)`, `compose_report(checks)` mantém unknown; não inventa torque, pinagem, material ou firmware. Simulação apenas de fixtures civis de baixo risco autorizadas, sem firmware no hardware.
- Separar descriptor CAD, relatório documental, resultados de simulador, evidência de montagem. Dependências ROBOFICINA, Mesa3D, biblioteca de peças; máquinas/energia não são homologadas por arquivo.
- Paralelo: inventário documental e testes de unidade/ref IDs; integração CAD e verificação de componentes só com fontes pinadas; relatório após as duas.
- Aceite: 20 conjuntos sintéticos civis, referências inválidas, unidades, peça órfã, declaração faltante, nenhuma escrita hardware. Não produzir instruções de armas, drones de ataque, guiagem ou qualquer sistema proibido.

### I06 · FCONSTRUTOR
**R/M condicional/P2:** motor de simulação de eventos discretos em MOTRIZ/ARGOS/ATLAS, bancada industrial civil; FOTRIZ é software, não planta física.
- Contrato `Station(id,capacity,service_distribution,queue_limit)`; `Arrival(time,job_type)`; `Layout(nodes,edges,units)`; saída throughput, espera p50/p95, utilização, descartes e seed.
- Código `validate_layout()`, `simulate(events,seed,horizon)` mantém heap de chegadas/conclusões, recursos e filas; `compare_layouts(a,b,same_seeds)` mede métricas; Pareto custo/espera/throughput, sem recomendar layout se dados insuficientes.
- Modelos de segurança industrial, consumo de energia, materiais e controle real ficam fora do MVP; não comandar planta, não fabricar. Entradas civis ilustrativas e dados fictícios.
- Paralelo: simulador de filas, catálogo de recursos e visualização; métricas comparativas só após fixture de fila conhecida.
- Aceite: 50 sementes, gargalo, recurso indisponível e demanda variável; conservação de jobs e tempo, monotonicidade esperada em cenário conhecido, comparação com cálculo analítico. Sem validar funcionamento industrial real.

### I07 · BIM V3
**R/P0:** evoluir BIM existente, não novo gerente. Usar trio, grafo/CAIN/MNEMOS e motos de evidência com autorização; evitar reprocessamento em loop.
- Contrato `Objective(id,scope_hash,goal,criteria)`, `Lease(worker,expires,revision,goal_hash)`, `Observation(state_hash,progress,proofs)`, `Replan(reason,allowed_capability)`.
- Código `scheduler.reserve(objective,expected_revision,quota)`, `observe.receipt(objective)`, `cycle_guard.compare(history)` considera estado/progresso/evidência, não só repetição de mensagem; `manager.replan(allowed_registry)` quando 3 ciclos sem avanço; `settle(lease,receipt)` valida versão, efeito e idempotência.
- Estado persistentemente por objetivo; retry apenas idempotente, caso de efeito desconhecido reconciliar e bloquear; prioridade a função nativa. Separar grafos/perfis; não interagir com NERAEL sem escopo.
- Paralelo: testes ciclo/lease e métricas; adaptadores MOTRIZ/RIP registrados depois. Depende do registro de capacidades e workflow tipado, FOTRIZ para composição de motores apenas.
- Aceite: 100 cenários sintéticos novos, 3 ciclos estagnados disparam replanejamento e não falsa conclusão; zero operação duplicada, nenhum recurso acima de cota. Medir latência e avanço confirmado.

### A01 · PLAYER — pixel art
**R/P1:** bancada dentro PLAYER, sem estúdio de jogos duplicado.
- Contratos `RasterProject(w,h,layers[],palette,frames[],revision)`; `PixelCommand(tool,points,rgba,layer,frame)`; `Delta(before_sha,after_sha,changed_pixels)`.
- Código `brush.stroke(points,brush)` rasterização inteira, `line.bresenham()`, `fill.flood4(seed,target)` limitada à seleção, `layer.composite(alpha)`, `history.undo(delta)`, `export.spritesheet(frames)`. Operações não destrutivas e zoom nearest-neighbor; arquivo original imutável.
- UI canvas, layers/paleta, timeline, undo/redo; armazenamento tiles/deltas para reduzir cópia. A exportação é artefato novo.
- Paralelo: raster puro, timeline e exportador; integração visual depois de contratos. Reutilizar motores auditados de design/PLAYER/FOTON; módulos de base beta somente com prova e autorização.
- Aceite: pixel exato em fixtures 16/64/256, preenchimento sem atravessar máscara, roundtrip PNG alpha, undo hash idêntico, spritesheet ordenada e frame duration.

### A02 · PLAYER — vetorial 2D
**R/P1:** bancada alinhada ao scene graph próprio; não construir editor geral duplicado nem substituir HIP Studio.
- Contratos `Scene(nodes{id,kind,path,transform,style,layer},revision)`; `Path(commands M/L/C/Q/Z,units)`; `Edit(id,op,args,expected_revision)`.
- Código `geometry.validate(path)`, `transform.compose(matrix3)`, `curve.flatten(tolerance)`, `clip.compute(shape)` por motor aprovado, `scene.edit(delta)`, `export.svg_safe(scene)` sem scripts/URLs externos. Booleanas incertas retornam erro, não simplificam silenciosamente.
- UI inspector de nós, layers, transform, clipping; preservar IDs e unidades. Rasterização só na exportação.
- Paralelo: núcleo path e transform, renderer/undo; A07 conversor depois, testes roundtrip.
- Aceite: curvas/buracos/clipping, transformação reversível dentro tolerância 10⁻⁶, render comparação autorizada, SVG só subset declarado.

### A03 · Especialistas visuais
**R/P0:** TRAÇO, VÉRTICE, IRIS/RECORTE, FOTON, COMPOSITOR, TEXTURA como capacidades e mesas; reutilizar MOTRIZ visual, não seis apps independentes.
- Contrato `VisualRequest(operation,asset_sha,params,mask_sha,output_type)`; `Preview(original_sha,preview_sha,layer_ops,quality,apply_allowed=false)`.
- Código `registry.resolve(operation,version)`, `adapter.validate_inputs()`, `render.preview(asset,mask,params)`, `metrics.evaluate(original,preview)`, `history.commit(preview_id,expected_revision,grant)` no host existente. Motor calcula, mesa preserva documento/undo; efeito externo não faz parte do motor.
- Usar catálogo visual real (texturas, composição, BRASA, crítica visual) e provas de candidatos separadamente; não presumir que um motor publicado seja instalado.
- Paralelo: contratos de preview, auditoria de cor/forma, lista de capacidades; integrar A01/A02/A05/A07/A08 depois.
- Aceite: preservar pixels fora da máscara e alpha em fixtures, 100% undo/sha, comparação de qualidade por métrica declarada e revisão humana.

### A04 · VIZI — duplicados
**R/P0:** evoluir MegaVisi/RIP existente; não lançar outro app por nome. Sem restaurar binário sinalizado nem desativar proteção.
- Contrato `FileRef(id,scope,size,sha256,kind,protected)`; `PairEvidence(kind,byte_equal,signals,location,confidence,review_required)`; `Group(anchor,refs,proofs)`.
- Código `inventory.group_by_size()`, `hash.verify_exact()`, `candidate.neighbors(fingerprint)`, `VIGIA_LOCAL evidence + GÊMEO/NEURONA` somente para sugerir, `group.connected_components()` sem confundir transitividade perceptual; valida pares antes de agrupar. Não há rotina de apagar no motor.
- Provas recentes sintéticas: VIGIA + dHash reduziu FP de identificadores; NEURONA-local maior cobertura, ainda FPs. VIGIA cromático opcional e treino protegido são candidatos, não homologação MegaVisi. Rigoroso = igualdade bytes/SHA verificada; semelhantes sempre revisão.
- Paralelo: hash/evidência multimodal, UI prévia, regras de preservação; qualquer operação Lixeira/quarentena exige seleção explícita e reversível pelo host e nunca todas cópias.
- Aceite: corpus independente por base e modalidade, precisão/recall/FPR por transformações, deriva/baixo prevalence, zero exclusão implícita, arquivo protegido intocado. Não usar fotos pessoais em QA publicado.

### A05 · Recorte/fundo
**R/M condicional/P1:** competência FOTON/IRIS, não novo editor sem lacuna.
- Contrato `MaskJob(asset_sha,width,height,positive_seeds,negative_seeds)`; `MaskResult(alpha_ref,boundary_uncertainty,preview_sha)`.
- Código `segment.seeded_graph()` ou motor nativo verificado, `refine.morphology(mask,small_kernel)`, `alpha.compose(rgba,mask)`, `metrics.compare(mask,ground_truth)`. As pistas precisam estar no domínio da imagem; preservar original e distinção máscara/arte.
- UI pincel positivo/negativo, incerteza e preview antes de exportar; armazenamento de máscaras editáveis por revisão.
- Paralelo: fixture ground truth e compositor alpha; segmentação só depois de fonte/contrato; integração de preview A03.
- Aceite: IoU e erro de alpha em imagens próprias sintéticas, cabelo/contornos adversariais, revisão quando baixo IoU, zero alteração fora do efeito ou no original.

### A06 · EDIFICA STUDIO
**R/P2, P condicional:** projeto civil visual/paramétrico, reaproveitar Mesa3D/SCAN3D/MIMESIS; Arquiteto Infinity excluído. Novo app só se fluxo independente comprovado.
- Contrato `Plan(units,levels,walls,openings,object_refs,revision)`; `Scene(mesh_refs,dimensions,unresolved)`; `Constraint(id,kind,targets,tolerance)`.
- Código `parse_geometry()`, `constraints.solve_subset()` (alinhamento/medida geométrica), `scene.rebuild_parametric()`, `quantities.estimate_geometry()`, `export.roundtrip()`. Sem preencher estrutura, carga, fundação ou certificação a partir de desenho.
- UI planta/cotas, 3D, níveis, bibliotecas, relatórios geométricos com alertas; layout não é projeto executivo.
- Paralelo: esquema paramétrico, renderer/medidas; exportador e validação cruzada depois. Depende de Mesa3D/SCAN3D e contratos de identidade.
- Aceite: 20 plantas sintéticas, unidade e roundtrip, cota conferida, geometria incompatível indicada como unknown. Revisão profissional para qualquer obra real.

### A07 · Pixel ↔ vetor
**R/M condicional/P1:** motor compartilhado, reaproveitar A01/A02; não app novo.
- Contrato `ConvertJob(source_type,asset_sha,scale,palette,alpha,tolerance)`; `Converted(output_ref,error,provenance,approximate)`.
- Código `rasterize.vector(scene,size,supersampling)`, `segment.raster(labels,palette)`, `trace.contours(mask)`, `fit.curves(points,tolerance)`, `compare.roundtrip(source,back)`. Pixel→vetor é aproximação; comparar erro geométrico/alpha e retornar raster original se falhar.
- Restringir SVG a elementos permitidos; nenhum script/fonte remota. Gradientes e texturas complexas podem exigir saída híbrida explícita.
- Paralelo: duas direções e avaliador independente; integração A02/A03 depois.
- Aceite: buracos, linhas finas, multi-camada, gradientes e alpha em fixtures autorais; curva dentro tolerância, erro pixel documentado, abstém em perda.

### A08 · Mimetismo funcional Canva/Canvas
**R/P1:** capacidades COMPOSITOR/Criador de Conteúdo e outros editores existentes, sem cópia de marca/ativos/identidade.
- Contrato `Template(scene,bindings,tokens,license)`; `BatchRow(id,fields)`; `LayoutReport(overflow,contrast,missing,preview_ref)`.
- Código `bind.values(template,row)` substitui campos tipados (não eval/HTML arbitário), `layout.solve(bounds,constraints)`, `render.preview()`, `audit.verify_claims_and_style()`, `export.batch(confirmed_rows)`. Erro de overflow/fonte ausente bloqueia aquele item.
- UI templates autorais, edição de objetos, dados por lote e revisão; scene graph preservado; saída editável.
- Paralelo: binding/layout, exportador e review; A03/A07 fornecem motor visual e conversão.
- Aceite: 30 linhas sintéticas multi-formatos, erro de campos, contrastes, overflow/alpha e reprodutibilidade, nenhum lote publicado automaticamente.

### A09 · Estúdio de comerciais
**R/P2:** mesa do Criador de Conteúdo/MARKETRON, não gerador de publicidade isolado; integrar fontes verificadas e autoria.
- Contrato `Brief(product_id,facts_refs,audience,formats,allowed_assets,claims_policy)`; `Storyboard(shots,duration,asset_refs,claims_refs)`; `RenderPreview(timeline,review_flags)`.
- Código `facts.validate(claim,source)`, `storyboard.plan(brief)`, `scene.compose(assets)`, `timeline.check(duration,sync)`, `render.preview()`, `review.approve_export()`. Alegação não comprovada vira pendência, não texto convincente inventado.
- Usar conteúdo/voz/imagem próprios ou autorizados; não replicar músicas protegidas, não publicar anúncio automaticamente.
- Paralelo: verificação de claims/brief e engine timeline, render depois dos contratos A03/A08/VID&A; PLAYER/Mesa3D somente capacidades aprovadas.
- Aceite: 20 briefings fictícios, toda alegação com fonte autorizada, duração e proporções, acessibilidade, zero publicação implícita, exportação só com revisão.

### A10 · PLAYER — consolidação de bancadas
**R/P0:** PLAYER continua único estúdio de jogos; aproveitar capacidades já testadas sem duplicar XODÓ ou projetos excluídos.
- Contrato `GameManifest(id,revision,assets,scenes,editor_capabilities,version_pins)`; `EditorEvent(schema,project,resource,delta)`; `PlaytestReport(receipts,baseline,regressions)`.
- Código `manifest.resolve_refs()`, `registry.select_bench(capability,version)`, `asset_store.cas_revision()`, `editor.apply_delta()`, `playtest.run_fixture()`, `export.pack()`. Uma fonte de verdade para cada recurso; referências quebradas bloqueiam a bancada, nunca duplicam automaticamente.
- UI navegação entre bancadas, projeto e histórico; uso comum de assets/render/editor/event bus; preservar jogos existentes.
- Paralelo: inventário de bench e manifesto, compatibilidade de assets e teste fixture; A01/A02/A03 entram só com provas. Não portar ferramentas apenas por nome.
- Aceite: 3 projetos autorais sintéticos da importação ao playtest/export, roundtrip recursos, regressão por bancada, controle de versões e nenhuma sobrescrita.

### A11 · PLAYER — execução simultânea
**R/P1:** coordenação pelo BIM/trio/workflow tipado; não novo gerenciador. FOTRIZ só orquestra séries de motores.
- Contrato `Job(project,task,dependencies,resource_budget,write_scope,receipt)`.
- Código `ready_set(dag)`, `governor.reserve(resources)`, `project_lock.acquire(write_scope)`, `dispatch_native(job_id)`, `receipt.reconcile()`. Dependência escrita serial; tarefas de leitura podem paralelizar se cota real.
- UI mostra slots/progresso por prova; cancelamento cooperativo; estado desconhecido não é conclusão ou retry.
- Paralelo: scheduler fixture, checkpoint, métricas; adapters por bancada em separado. Depende I07/A10 e registro de capacidades; sem iniciar todas janelas por padrão.
- Aceite: 1/2/4 jobs, comparativo de throughput/latência real depois; sem deadlock, zero escrita concorrente no mesmo recurso, retomada igual ao baseline.

### A12 · Estúdio Meta4 / assistente desenvolvimento
**R/P1:** NexSQL, DETETIVE, RIP e utilitários autorizados; separar cliente e manter modo leitura.
- Contrato `Case(scope_id,synthetic_schema,trace_refs,filters,controls)`; `QueryPlan(read_only,allowlist,params,limitations)`; `Hypothesis(test_ids,evidence,unknowns)).
- Código `normalize.metadata()`, `trace.correlate(nodes,methods,rows)`, `sql.parse_readonly(ast,allowlist)`, `query.plan(params)`, `compare.control_vs_target()`, `report.sanitize()`. Rejeitar DML/DDL, multi-statements, funções de efeito desconhecido e credenciais. Dados/identificadores de cliente nunca entram no Git/grafo geral.
- UI árvore de objetos, trace, hipóteses e controles, relatório local; sem execução automática de alteração.
- Paralelo: parser SQL lógico/físico e evidência de dependência, visores; somente fixture sintética. Depende NexSQL/RIP/DETETIVE/A13.
- Aceite: 40 casos artificiais de posicionamento, filtro, agendamento, template, consultas leitura; prova de equivalência de controle e zero vazamento entre escopos.

### A13 · MÃOS
**R/P2:** motor de interação autorizada via API/UIA, não acesso arbitrário. Reusar OTA/OCROTA/New API.
- Contrato `ActionPlan(session,window_id,element_id,authorized_scope,expected_state,action,args)`; `Observation(result,changed_state,receipt)`.
- Código `resolve.provider(action_id)`, `guard.validate_scope_and_focus()`, `confirm.action_preview()`, `invoke_registered_action()`, `observe.verify_postcondition()`; se foco/estado muda, recusar. Sem copiar senha, clicar em itens não identificados ou burlar permissões.
- Adaptadores de plataforma fechados e contrato único. Um pedido para observar não autoriza ação.
- Paralelo: guardas, fixtures de árvore acessível e recibos; integração platform-specific após revisão. Depende I04 e capacidade registrada.
- Aceite: 30 sessões simuladas de foco, escala, elemento ambíguo, cancelamento/expiração; zero ação fora de escopo; registrar não observado.

### A14 · DETETIVE
**R/P1:** recuperar base existente; não duplicar investigação NexSQL ou RIP. Motor de evidências e hipóteses.
- Contrato `Evidence(id,source_sha,kind,scope,observed_at)`; `Hypothesis(id,predictions,contradictions,test_plan)`; `Experiment(control,target,expected,actual)`.
- Código `normalize.trace()`, `graph.link(evidence)`, `hypothesize(allowed_rules)`, `choose_test(cost,discrimination)`, `update_evidence(h,controls)`, `report.unresolved()`. Diferenciar fato, inferência e hipótese; negatividade não prova causa sem controle.
- UI casos, timeline, fontes e hipóteses; integração com CAIN só alternativas, EXEGESE/Executor somente testes autorizados e leitura.
- Paralelo: ingestão/sanitização A12 e núcleo de hipóteses; fixtures reproduzíveis antes do adaptador real.
- Aceite: 40 falhas artificiais com causas múltiplas, falso positivo, fonte ausente, timeout; hipótese só aceita com testemunha independente, ausência de dados fica unknown.

### A15 · Navegador baixo consumo
**R/P1:** extensão/gestor opcional, não criar motor web. Opera e sessões originais preservados.
- Contrato `TabState(id,group,active,pinned,editing,media,download,last_used,discardable)`; `Plan(protected,eligible,estimated_savings,restore_refs)`.
- Código `protect(tab)` inclui estados indeterminados, `rank_lru(eligible)`, `plan_discard(max_n,budget)`, `host.discard(tab_id,grant)` via API documentada, `restore(ref)`. Sem fechar sessão, ler histórico privado ou intervir em formulários por inferência.
- UI agrupamento/estado, custo medido e preview; restauração seletiva. Compatibilidade de navegador/API verificada antes.
- Paralelo: política de tab fixture, medição RAM/CPU e interface; navegador real só quando autorizado.
- Aceite: 5/20/50 abas sintéticas/autorizadas, proteger formulário/mídia/call/download; medir RSS total/p95 restauração e taxa de falha; não prometer economia se negativo.

### A16 · Animação geométrica cíclica
**R/M condicional/P1:** motor de trajetória e continuidade para FOTON/PLAYER/CIS/VID&A; referência autoral, não substituir motores de design.
- Contrato `LoopSpec(shape_refs,mask,period,sample_rate,curve_params,reduce_motion)`; `Frames(refs,continuity_metrics,alpha)`.
- Código `trajectory.sample(t_mod_period)`, `interpolate.position_velocity()`, `render.masked_transform()`, `loop.verify(first,last,velocity)`, `export.preview()`. Caminho periódico por funções suaves; sem alterar identidade, flashes por padrão, respeitar redução de movimento.
- UI geometria/máscara, timeline e preview; controle de tempo independente da renderização.
- Paralelo: trajetória e avaliador continuidade, render e exportador após contrato A03.
- Aceite: 60 ciclos sintéticos, continuidade posição/velocidade dentro tolerância, alpha preservado, FPS/memória medidos, nenhum flash não solicitado.

### A17 · FOTRIZ
**R/P0, M condicional:** mesa/módulo superior de receitas e famílias no MOTRIZ; não nova fábrica de motores individuais. Se prova de lacuna justificar, API separada sem duplicar programa.
- Contratos `SeriesSpec(seed,objective,source_hash,budget,stages[],baseline,gate)`, `Stage(capability@version,typed_ports,deps,resource_requirements,lease)`, `Receipt(stage,attempt,input_hash,output_hash,proof)`.
- Código R0 existente: `compile_series` valida catálogo/prova/ciclo/tipos/cota; `checkpoint/simulate` simula recursos, lanes, retry, cache, falha; `convergence` compara prova baseline/candidato. Não despatcha motor real. R1 futuro exige adaptação do registro RIP/MOTRIZ e execução autorizada; ver FOTRIZ-ARQUITETURA-R2.md.
- Paralelo: adaptador de capacidades, ledger/checkpoint, benchmark, UI de esteiras; execução nativa e convergência real somente após contratos/provas. BIM/ATLAS/CAIN fornecem papéis, CERBERUS/PTSA provas independentes.
- Aceite R0 demonstrado: 16/16 unitários; 6 tarefas 18→12 ticks simulados, 100 jobs 300→77 ticks, cota e retomada determinística. Aceite real ainda pendente: provas por motor e composição, desempenho real, segurança e rollback integrado.

## 2. Dependências e frentes aceleráveis
P0 futuro: contratos/registro de capacidades + evidência/QA, I07 BIM, A03 visual compartilhado, A04 duplicados protegidos, A10 PLAYER consolidado, A17 FOTRIZ. Essas frentes correm em paralelo **em cópias e contratos**; não aplicar várias mudanças no mesmo app ao mesmo tempo. P1: financeiro/I02, gestos, pixel/vetor/recorte/layout, DETETIVE/Meta4, navegador e animação. P2: observação/ação multi-plataforma, engenharia/civil e comerciais; exigem provas externas/autorizações específicas.
- Lane C (contratos): inventário, tipos, versionamento, registros, QA independentes.
- Lane V (visual): A01/A02/A03/A05/A07/A08/A16, compartilhando scene graph e preview; A04 separa evidência de descarte.
- Lane O (orquestração): I07/A11/A17 e RIP; dependem do registro de capacidades.
- Lane D (dados): I01/I02/A12/A14; POLIFILTRO/OFÍCIO/FAVO candidatos separados, sem dados pessoais em Git.
- Lane P (percepção): I03/I04/A13, primeiro fixtures/guardas.
- Lane E (civil): I05/I06/A06, modelos documentais/simulação civil apenas, gate profissional.
- Lane U (usuário): A09/A15, assets/fontes autorizadas e interface de revisão.
Acelerar combinando contratos/fixtures comuns e jobs independentes, não copiando bancos/treinando tudo novamente. Quando duas frentes precisam da mesma versão de motor, primeiro travar versão+SHA; testes independentes, instalação serializada. 
