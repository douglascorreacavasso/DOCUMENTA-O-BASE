# Caderno de ideias futuras — normalização técnica R1
**Estado:** proposta documental candidata. Não autoriza desenvolvimento, instalação nem alteração em programas da fila atual. Organizado a partir das ideias existentes, preservadas no documento mestre. Nenhuma credencial, caminho pessoal ou registro de cliente é incluído. Nomes provisórios não significam criação de repositório. As propostas são arquitetura e pseudocódigo; funcionalidades e testes descritos não foram implementados.

## 0. Governança e classificação
A ordem original 1–6 é preservada, assim como a numeração do adendo 01–10; os itens subsequentes são classificados separadamente. Não reabrir Arquiteto Infinity, Studio Games ou outros programas excluídos. Distinguir motor reutilizável, bancada de programa existente e projeto novo somente com lacuna comprovada. Os fornecedores externos são referências primárias a validar quanto à licença, recursos, compatibilidade e custo antes de adoção. O catálogo MOTRIZ não é prova funcional de todo item.

**Portões comuns:** (1) inventário por SHA e contrato; (2) intenção e entrada autorizadas; (3) contraste com competência existente; (4) código candidato em ambiente isolado; (5) testes de contrato, controle/contraexemplo, concorrência e limites; (6) não regressão, prova e rollback; (7) recibo nativo; (8) promoção após revisão. Cada proposta passa pelo fluxo correspondente do BIM/RIP, não intervenção silenciosa.

## 1. Inventário e matrizes de propostas
### I01 — FINANCEIRO
**Escopo, destino e telas:** Módulo de finanças pessoais local; manter três telas originais (lançamentos, regras/contas, resumo), dados privados.

**Arquitetura e módulos:** Ingestão → extração de campos → revisão → livro-caixa → regra → relatórios. Módulos: transcrição autorizada, normalizador de moeda/conta, ledger imutável, motor de regras versionado, detector de anomalia, exportador planilhas.

**Lógica concreta (pseudocódigo):** `registrar(evento): normalizar_decimal(); se campos incertos, pedir_revisao(); deduplicar(id_origem); aplicar_regras_por_prioridade(); gravar_atomicamente(); gerar_resumo();`

**Integrações / fronteiras:** Reaproveitar CCS, Fábricas de Regras/Fórmulas, MOTRIZ; não recomenda ou transfere investimentos automaticamente. Regras fiscais/rendimentos sempre fonte/data vigente.

**Prova e aceite:** Oráculo: centavos exatos, estorno, duplicata, teto, mês/ano, ausência de taxa; dados sintéticos; comparação com planilha de referência.

**Fonte primária de referência:** https://actualbudget.org/docs/budgeting/rules/. (A referência é técnica, não comprova implementação ou licença de integração.)

### I02 — IMPOSTOS
**Escopo, destino e telas:** Complemento do financeiro; telas ano/base legal, conferência de obrigatoriedade, rascunho copiável e aulas explicativas.

**Arquitetura e módulos:** Ingestor de fontes oficiais → índice por vigência → normalizador de fatos → avaliador de regras → relatório citável → quiz e esclarecimento. Módulos: repositório legal versionado, regras por exercício, cruzamento ledger, assistência ao preenchimento.

**Lógica concreta (pseudocódigo):** `avaliar(ano,fatos): regras=selecionar_vigentes(ano); se regra_incompleta ou fato_ausente: marcar_indeterminado(); retornar_criterios_com_proveniencia(); gerar_rascunho_revisavel();`

**Integrações / fronteiras:** Fábrica de Regras/Receitas/Fórmulas, Pesquisador, FINANCEIRO. Sem enviar declaração nem aconselhar com alíquotas não verificadas.

**Prova e aceite:** Fixtures casos limítrofes, mudança de ano, rendimentos incompatíveis, fonte ausente; revisão humana da regra e nenhuma decisão sem período.

**Fonte primária de referência:** https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/abril/receita-federal-publica-201cperguntas-e-respostas-irpf-2026201d-com-orientacoes-atualizadas-aos-contribuintes/. (A referência é técnica, não comprova implementação ou licença de integração.)

### I03 — VISAMOVI
**Escopo, destino e telas:** Gestos e movimentos corporais, não biometria facial; telas aprendizado de gesto, mapa de comandos e validação.

**Arquitetura e módulos:** Captura opt-in → pontos corporais/mãos → normalização pela pose/escala → segmentação temporal → classificador com abstenção → verificação → binding de comando permitido; gravações locais somente com consentimento.

**Lógica concreta (pseudocódigo):** `classificar(seq): features=normalizar_keypoints(seq); c=distancia_temporal(features,exemplos); se confianca<limiar ou contexto_inativo: ignorar(); confirmar_gesto(); emitir_evento_sem_acao_implicita();`

**Integrações / fronteiras:** VOTRA, ÍRIS, OTA, ANIMA, MOTRIZ. Não clonar percepção existente; comandos de efeito pedem autorização explícita.

**Prova e aceite:** Treino/teste por sessões independentes, movimentos similares, oclusão e falsos disparos; registrar taxa de abstenção, latência e precisão.

**Fonte primária de referência:** https://github.com/google-ai-edge/mediapipe. (A referência é técnica, não comprova implementação ou licença de integração.)

### I04 — OLHO DE DEUS
**Escopo, destino e telas:** Observador PC/web/Android em sessão explicitamente autorizada, interface original de 2 telas + botão flutuante; captura de elementos/fluxo autorizada.

**Arquitetura e módulos:** Captura visual opt-in → árvore UIA/DOM autorizada → correlacionar eventos → mascarar dados sensíveis antes de gravar → pacote de evidências → diagrama. Módulos: providers por plataforma, marcador de sessão, privacidade, design tokens, exportação.

**Lógica concreta (pseudocódigo):** `capturar(sessao,alvo): validar_allowlist_e_usuario(); frame=provider.snapshot(alvo); redigir_segredos(frame); eventos=coleta_minima(); guardar_com_timestamp(); exportar_sem_credenciais();`

**Integrações / fronteiras:** OTA, OCROTA, VOTRA, MRC/MCRF, Fábricas, MOTRIZ; não interceptar credenciais/requisições privadas, contornar sandbox, DRM ou restrições; nada fora do alvo.

**Prova e aceite:** Fixtures autorizados, mudança de foco e parada, nenhum dado secreto no pacote, correlação eventos/telas, fallback quando acessibilidade ausente.

**Fonte primária de referência:** https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-treeoverview. (A referência é técnica, não comprova implementação ou licença de integração.)

### I05 — ECONSTRUTOR
**Escopo, destino e telas:** Bancada civil de integração CAD/circuitos/firmware; telas peças, esquema, simulação/validação e gravação separada.

**Arquitetura e módulos:** Importar CAD e BOM → validação de geometria/unidades → mapa de circuito → simulador → teste firmware em fixture → relatório. Módulos: adaptador CAD, ERC/DRC via ferramenta nativa, simulador, catálogo de componentes, documentação e evidência.

**Lógica concreta (pseudocódigo):** `avaliar(projeto): checar_unidades_e_pecas(); circuito=validar_esquema(); resultados=simular_em_modelo_autorizado(); se nao_conforme: produzir_pendencias(); gerar_relatorio_sem_gravar_hardware();`

**Integrações / fronteiras:** ROBOFICINA, Mesa3D, SCAN3D, DÉDALO, CINÉTICA, MATERIA, HEFESTO. Projeto civil apenas, componentes de alimentação e limites precisam ser validados por especialista; nunca contornar intertravamentos.

**Prova e aceite:** Conferência de BOM/units, fixtures de circuitos baixos riscos, simulação versus referência, nenhuma gravação sem alvo/consentimento. O conceito térmico é hipótese a avaliar por balanço de energia, não promessa de geração.

**Fonte primária de referência:** https://docs.kicad.org/. (A referência é técnica, não comprova implementação ou licença de integração.)

### I06 — FCONSTRUTOR
**Escopo, destino e telas:** Projeto e simulação de processos industriais civis, não comando de planta real; telas layout, estações, fluxo e indicadores.

**Arquitetura e módulos:** Entrada planta/volume/objetivo → representação de restrições → layout alternativo → simulação de eventos discretos → métricas → seleção com Pareto. Módulos: capacidade, filas, layout, recursos, gargalos, relatórios.

**Lógica concreta (pseudocódigo):** `simular(layout,demanda,seed): criar_estacoes_e_filas(); executar_eventos_ate(horizonte); registrar_throughput_espera_consumo(); comparar_layouts_com_mesma_seed();`

**Integrações / fronteiras:** ROBOFICINA, Mesa3D, ATLAS, ARGOS, MOTRIZ; não duplicar FOTRIZ (software vs fábrica física). Fábrica de filamento permanece conceito, exige especialistas e controles de segurança reais.

**Prova e aceite:** Modelo de filas conhecido, gargalo inserido, indisponibilidade, validação de área e comparação baseline; sem alegar segurança industrial.

**Fonte primária de referência:** https://simpy.readthedocs.io/en/stable/simpy_intro/shared_resources.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### I07 — BIM V3
**Escopo, destino e telas:** Evolução do BIM existente; manter hubs, slots e anel de grafos sem outro gerenciador. Tela de estado de slots, leases, objetivo e recibos.

**Arquitetura e módulos:** Objetivo → escolher slot autorizado → lease → trabalho verificável → grafo → replanejamento; governador protege recursos; monitor de ciclo detecta falta de progresso. Módulos: ledger global, fila, dispatcher, contratos, bloqueio de ciclo, auditoria.

**Lógica concreta (pseudocódigo):** `ciclo(obj): estado=observar(); se repeticao_sem_progresso(estado): consultar_gerente_e_grafo(); escolher_capacidade_autorizada(); emitir_recibo(); se prova_inconclusiva: bloquear_e_explicar();`

**Integrações / fronteiras:** BIM, ÍMPETO/EXEGESE/Executor, CAIN, MNEMOS, MOTRIZ, RIP. Não misturar grafos ou perfis de NERAEL; não alterar programas fora de suas funções nativas.

**Prova e aceite:** Conflito de leases, falha parcial, recuperação determinística, repetição e mudança de estado, orçamento e provas sem falso sucesso.

**Fonte primária de referência:** https://docs.python.org/3/library/graphlib.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A01 — PLAYER — PIXEL ART
**Escopo, destino e telas:** Bancada especializada no PLAYER, reaproveitar capacidades da base beta sem manter um novo Studio Games. Telas canvas, camadas/paletas, timeline/spritesheet.

**Arquitetura e módulos:** Editor raster em matriz RGBA, pincéis e operações por comando, histórico undo/redo, animação frame a frame, exportador PNG/metadados. Módulos: canvas, máscara, comandos, camadas, timeline, preview.

**Lógica concreta (pseudocódigo):** `aplicar(comando,projeto): validar_limites(); delta=renderizar_pixel_exato(comando); registrar_undo(delta); atualizar_preview(); exportar_com_alpha();`

**Integrações / fronteiras:** PLAYER, capacidades auditadas de Studio Games (somente migração autorizada), FOTON, conversor compartilhado.

**Prova e aceite:** Zoom pixel-perfect, brush, linha, balde, seleção, onion skin, frame duration, alpha e ida/volta de projeto.

**Fonte primária de referência:** https://docs.godotengine.org/en/stable/tutorials/2d/2d_sprite_animation.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A02 — PLAYER — VETORIAL 2D
**Escopo, destino e telas:** Bancada vetorial no PLAYER, não remover HIP Studio generalista. Telas objetos, nós/caminhos, camadas, conversão e exportação.

**Arquitetura e módulos:** Scene graph editável → operações geométricas → estilo/preenchimento → preview → SVG/PNG. Módulos: Bezier, booleanas, clip, transform, texto, histórico.

**Lógica concreta (pseudocódigo):** `editar(path,acao): geometria=validar_path(); aplicar_operacao_sem_perder_ids(); testar_reversibilidade(); renderizar_previa(); exportar_svg();`

**Integrações / fronteiras:** PLAYER + VÉRTICE/IRIS e conversor PIXEL↔VETOR, sem outro editor geral.

**Prova e aceite:** Curvas, buracos, clipping, gradiente, alinhamento, undo, compatibilidade SVG e rasterização visual controlada.

**Fonte primária de referência:** https://www.w3.org/TR/SVG2/paths.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A03 — ESPECIALISTAS VISUAIS
**Escopo, destino e telas:** TRAÇO, VÉRTICE, IRIS/RECORTE, FOTON, COMPOSITOR, TEXTURA como competências compartilhadas; não criar 6 apps sem lacuna. Uma mesa por competência.

**Arquitetura e módulos:** Importar referência autorizada → projeto editável → operar camadas/máscaras/caminhos → renderizar → review. Módulos raster/vetor, seleção não destrutiva, composição, cor/material, textura.

**Lógica concreta (pseudocódigo):** `despachar(operacao,projeto): resolver_motor_por_contrato(); preservar_original(); executar_em_copia(); comparar_preview(); registrar_historico();`

**Integrações / fronteiras:** MOTRIZ, PRISMA/Minirender, FOTON, IRIS, PLAYER, CIS, CROMAVÉU. Realce negativo do entorno é visual, não gravado no original.

**Prova e aceite:** Comparar funções existentes, máscaras não destrutivas, exportação editável, queda de qualidade explícita; sem avaliação artística unicamente por métrica.

**Fonte primária de referência:** https://www.w3.org/TR/SVG2/paths.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A04 — VIZI — DUPLICADOS
**Escopo, destino e telas:** Aplicativo ou evolução da referência existente para fotos/documentos/áudio/vídeo; telas varredura, grupos, comparação e revisão protegida.

**Arquitetura e módulos:** Varredura por escopo → tamanho/SHA → fingerprints de conteúdo autorizado → agrupar → prova visual/trecho → escolher preferências → confirmar Lixeira/quarentena. Módulos: inventário, hashes, comparadores, grupos, preview, transação reversível.

**Lógica concreta (pseudocódigo):** `comparar(a,b): se sha256(a)==sha256(b): exato(); senao: calcular_similaridade_e_evidencia(); separar(exato,similar,contido); se ambiguidade: revisar();`

**Integrações / fronteiras:** MegaVisi/RIP já pendente de revisão, BIM/organizador; preservar direitos das fontes e não executar binários sinalizados; nunca reconstruir conteúdo protegido nem apagar fontes sem autorização.

**Prova e aceite:** Fixtures próprios com iguais, semelhantes, diferentes, trechos e metadados; veto à deleção de todas cópias, rollback e memória por lote.

**Fonte primária de referência:** https://docs.python.org/3/library/hashlib.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A05 — RECORTE E REMOÇÃO DE FUNDO
**Escopo, destino e telas:** Competência especializada com bancada não destrutiva; telas original/resultado, ferramentas de máscara e exportação.

**Arquitetura e módulos:** Segmentação → máscara editável → refinamento de borda → composição alpha → avaliação. Módulos: seleções, máscara, refino, transparência, preview e lote opt-in.

**Lógica concreta (pseudocódigo):** `recortar(img,marcas): mask=segmentar_com_pistas(); refinar_bordas(); comparar_original(); retornar(mask,rgba,incerteza); preservar_original();`

**Integrações / fronteiras:** IRIS/OTA/OCROTA/FOTON, conversão compartilhada. Só app próprio se não houver lacuna atendida; sem aplicar marca ou editar fonte persistentemente por default.

**Prova e aceite:** Fotos/desenhos próprios, cabelo/borda fina e fundos parecidos; IoU de máscara, erro de alpha, revisão visual e undo.

**Fonte primária de referência:** https://github.com/opencv/opencv. (A referência é técnica, não comprova implementação ou licença de integração.)

### A06 — EDIFICA STUDIO
**Escopo, destino e telas:** Proposta de ambientes e edifícios visual/paramétrica; telas planta/cotas, biblioteca, 3D/render, seções e exportação.

**Arquitetura e módulos:** Modelo geométrico em unidades → objeto paramétrico → restrições → cenário 3D → quantitativo/exportação. Módulos: catálogo, planta, medidas, níveis, layout, render.

**Lógica concreta (pseudocódigo):** `montar(planta): validar_escala(); resolver_restricoes_geometricas(); gerar_cenas_editaveis(); exportar_modelo_com_origem_e_medidas();`

**Integrações / fronteiras:** Mesa3D, SCAN3D, MIMESIS, PRISMA/Minirender. Arquiteto Infinity excluído; não reutilizar sua identidade. Não emitir projeto executivo/certificação estrutural.

**Prova e aceite:** Geometria, cotas, escala, roundtrip, interferência visual; projeto real exige habilitação profissional.

**Fonte primária de referência:** https://github.com/FreeCAD/FreeCAD. (A referência é técnica, não comprova implementação ou licença de integração.)

### A07 — PIXEL ↔ VETOR
**Escopo, destino e telas:** Motor compartilhado bidirecional, não programa duplicado. Tela técnica comparação/preview com tolerância e erro.

**Arquitetura e módulos:** Rasterizador determinístico vetor→pixel; segmentador/vetorizador aproximado pixel→vetor; avaliador de contorno/paleta/alpha/escala; modo híbrido; exportação.

**Lógica concreta (pseudocódigo):** `converter(src,destino): se vetor: rasterizar(parametros); senao: segmentar_contornos(); ajustar_curvas(); medir_erro(); se erro>limite: manter_raster();`

**Integrações / fronteiras:** PLAYER, FOTON, RIP/CIS, ORIGAMI, COMPOSITOR, Criador de Conteúdo, IRIS. Não inventar detalhes perdidos.

**Prova e aceite:** Roundtrip em fontes autorais, buracos, gradientes, multi-camada, anti-alias e preservação alpha; recusa perda acima de limiar.

**Fonte primária de referência:** https://www.w3.org/TR/SVG2/paths.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A08 — MIMETISMO FUNCIONAL CANVA/CANVAS
**Escopo, destino e telas:** Melhorias nos editores existentes, sem copiar identidade/ativos proprietários. Componentes de UI: composição, templates autorais, redimensionamento e lote.

**Arquitetura e módulos:** Scene graph e comandos comuns → layout responsivo → render SVG/Canvas → variáveis de dados → lote → revisão/exportação. Módulos: editor de objetos, tokens, data binding, preview, audit/undo.

**Lógica concreta (pseudocódigo):** `gerar_lote(template,dados): validar_campos_e_licenca(); para linha: aplicar_bindings(); checar_layout(); preview(); confirmar_exportacao();`

**Integrações / fronteiras:** COMPOSITOR, Criador de Conteúdo, FOTON/IRIS, PLAYER, VID&A, PRISMA, RIP/CIS. Cada receptor mantém seus recursos; Canva somente referência de fluxo.

**Prova e aceite:** Fixtures próprios tamanhos/formatos, overflow, contraste, objetos editáveis, lote inválido e replay; nada copiar da marca.

**Fonte primária de referência:** https://www.canva.com/help/image-editor/. (A referência é técnica, não comprova implementação ou licença de integração.)

### A09 — CRIADOR DE CONTEÚDO — ESTÚDIO DE COMERCIAIS
**Escopo, destino e telas:** Mesa especializada no MARKETRON/Criador de Conteúdo com submesas briefing, produto digital, cena, roteiro, timeline, revisão e entrega.

**Arquitetura e módulos:** Briefing → fato/proveniência → produto/cena → composição → roteiro → render e revisão. Módulos token de campanha, biblioteca autorizada, cenas/objetos, timeline, verificador de afirmações, exportador.

**Lógica concreta (pseudocódigo):** `montar_comercial(briefing): fatos=validar_catalogo(); storyboard=planejar(); cena=montar_referencias_autorizadas(); revisar_claims(); renderizar_preview(); aguardar_aprovacao();`

**Integrações / fronteiras:** VA, Pesquisador/Analista de Marketing, PLAYER, Mesa3D, SCAN3D, MIMESIS, FOTON/IRIS, VID&A, PRISMA. Sem publicar anúncios automaticamente, usar materiais licenciados.

**Prova e aceite:** Verificação de produto/fatos, sincronia visual, duração, acessibilidade, proporções e receitas reprodutíveis; validar com conteúdos próprios.

**Fonte primária de referência:** https://docs.blender.org/manual/en/latest/animation/index.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A10 — PLAYER — CONSOLIDAÇÃO DE BANCADAS
**Escopo, destino e telas:** PLAYER único estúdio de jogos; consolidar funções comprovadas sem duplicar Xodó ou outros. Telas de projeto, mapa, entidades, arte, história, áudio, lógica/teste/exportação.

**Arquitetura e módulos:** Manifesto de projeto, recursos versionados, editor de entidades/cenas, composição de bancadas, reprodução integrada e exportador. Módulos por domínio, contratos e comunicação única.

**Lógica concreta (pseudocódigo):** `abrir_projeto(id): resolver_manifesto(); carregar_bancadas_por_capacidade(); validar_referencias(); adaptar_eventos(); executar_playtest_em_copia();`

**Integrações / fronteiras:** Player já existente, motores MOTRIZ e ferramentas da base beta só quando comprovadas; sem criar estúdios de jogos paralelos.

**Prova e aceite:** Fluxo autoral completo importação→jogabilidade→exportação, corridas de regressão e persistência de recursos.

**Fonte primária de referência:** https://docs.godotengine.org/en/stable/tutorials/2d/introduction_to_2d.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A11 — PLAYER — EXECUÇÃO SIMULTÂNEA
**Escopo, destino e telas:** Modo futuro de concorrência de bancadas/programas; gerenciar janelas/processos reais e checkpoints, sem lançar todos por padrão.

**Arquitetura e módulos:** Objetivo → DAG de tarefas → recursos independentes → iniciar etapas prontas → provas/reconciliação → status. Módulos coordenação, slots, filas, mutex por projeto, mensagens tipadas.

**Lógica concreta (pseudocódigo):** `agenda(player): pronto=dependencias_resolvidas(); reservar_se_orcamento(); rodar_em_copia(); confirmar_receipt(); pausar_ou_replanejar_se_falha();`

**Integrações / fronteiras:** PLAYER e BIM/Trio de Proatividade; FOTRIZ só para composição de motores, não gerência do runtime inteiro.

**Prova e aceite:** Teste 1/2/4 trabalhos, disputa de recurso, cancelamento, retomada, recusa de escrita concorrente e ordem preservada.

**Fonte primária de referência:** https://docs.python.org/3/library/graphlib.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A12 — ESTÚDIO META4 / ASSISTENTE DE DESENVOLVIMENTO
**Escopo, destino e telas:** Ferramenta profissional separada por cliente; telas navegação, objetos/consultas, traces, hipóteses/casos e relatório técnico.

**Arquitetura e módulos:** Importar evidências locais autorizadas → normalizar metadados → mapa dados/eventos → SQL somente leitura → reproduzir controle/caso → prova e documentação. Módulos de tradutor, visor, analisador de dependências, sanitização, exportação.

**Lógica concreta (pseudocódigo):** `investigar(caso): confirmar_escopo(); coletar_evidencia_minima(); analisar_trace(); testar_consulta_leitura_com_allowlist(); registrar_controle_e_limitacao();`

**Integrações / fronteiras:** NexSQL, RIP, DETETIVE, OTA/OCROTA, MÃOS. Dados, SQL e identificadores reais de cliente jamais publicados ou treinados no grafo geral; sem DML/DDL.

**Prova e aceite:** Fixtures sintéticos de schema, posicionamento, filtros, template e erro, controle somente leitura, nenhuma exposição entre clientes.

**Fonte primária de referência:** https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-treeoverview. (A referência é técnica, não comprova implementação ou licença de integração.)

### A13 — MÃOS
**Escopo, destino e telas:** Motor de interação autorizada local e remota, não autonomia irrestrita. Telas sessão selecionada, ação planejada, confirmação visual, log.

**Arquitetura e módulos:** Resolver janela e alvo → validar escopo/estado → ação acessível autorizada → ler resultado → recibo → parada ao mudar foco. Módulos adaptador UIA/API, guardas de alvo/foco, confirmação, registro mínimo.

**Lógica concreta (pseudocódigo):** `agir(pedido): se alvo_nao_autorizado ou estado_divergente: recusar(); mostrar_acao(); se aprovado: chamar_provider(); observar_resultado(); registrar_sem_segredos();`

**Integrações / fronteiras:** OTA/OCROTA, New API, EXEGESE, Executor Universal; priorizar APIs nativas e não burlar permissões, não capturar senhas.

**Prova e aceite:** Fixtures próprios perder foco, escala, seleção errada, pausa humana, erro de acesso, zero ação fora da allowlist.

**Fonte primária de referência:** https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-treeoverview. (A referência é técnica, não comprova implementação ou licença de integração.)

### A14 — DETETIVE
**Escopo, destino e telas:** Recuperar base antiga validada em vez de duplicar; painel casos, investigação, timeline e provas.

**Arquitetura e módulos:** Entrada problema → normalizar evidência → hipóteses concorrentes → testes pequenos autorizados → matriz de confiança → relatório. Módulos parser traceback, grafo dependências, analisador DB somente leitura, dedução, replay.

**Lógica concreta (pseudocódigo):** `investigar(sintoma): hipóteses=gerar_com_evidencia(); para h autorizada: teste_controle(); teste_reproducao(); atualizar_confianca(); registrar_lacunas();`

**Integrações / fronteiras:** Base antiga própria, ÍMPETO/EXEGESE/Executor, NexSQL, MÃOS/OTA/OCROTA, CAIN. Não misturar evidência de clientes; não executar alterações automaticamente.

**Prova e aceite:** Casos sintéticos, falsos positivos, dependência/dado ausente, retomada, cadeia verificável, revisão de hipóteses.

**Fonte primária de referência:** https://docs.python.org/3/library/traceback.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A15 — NAVEGADOR DE BAIXO CONSUMO
**Escopo, destino e telas:** Começar extensão/gestor de sessão sobre browser mantido, não novo motor web; telas sessões, grupos, histórico, uso de recursos.

**Arquitetura e módulos:** Inventário de abas autorizadas → snapshot grupos/janelas → classificar estado → descartar aba permitida → restauração seletiva → métricas. Módulos: gerenciamento sessão, proteção de formulários/mídia/download, política memoria, snapshot/rollback.

**Lógica concreta (pseudocódigo):** `economizar(abas): protegidas=ativo_fixado_edicao_download_chamada(); para aba_em_excesso_nao_protegida: descartar_api_suportada(); salvar_referencia(); reabrir_sob_demanda();`

**Integrações / fronteiras:** Aproveitar APIs Chrome/Chromium compatíveis; Opera intacto; nenhum bypass DRM/termos ou coleta de histórico não autorizada.

**Prova e aceite:** Comparar RAM total e CPU 5/20/50 abas, restauração de sessão, latência e proteção de edição; ganho só se medido.

**Fonte primária de referência:** https://developer.chrome.com/docs/extensions/reference/api/tabs. (A referência é técnica, não comprova implementação ou licença de integração.)

### A16 — ANIMAÇÃO GEOMÉTRICA CÍCLICA
**Escopo, destino e telas:** Competências MOTRIZ, mesa FOTON e efeito CIS, preservar imagem original. Telas geometry, máscara, vetor de movimento, timeline/loop e preview.

**Arquitetura e módulos:** Análise de contorno e simetria → campo de movimento procedural → interpolação e deformação mascarada → fechamento loop → exportação GIF/WebM/SVG/CSS; módulos análise, trajetória, render, avaliação.

**Lógica concreta (pseudocódigo):** `animar(img,param): formas=segmentar(img); traj=movimento_periodico(formas); frames=renderizar_com_mascara(); medir_continuidade_pos_vel(); recusar_se_perda_identidade();`

**Integrações / fronteiras:** HEM, PLAYER, FOTON, CIS, VID&A, ANIMA, CROMAVÉU. Marketron fora; arte própria/autorizada, reduzir movimento/fotossensibilidade.

**Prova e aceite:** Continuidade primeiro/último quadro, erro de contorno/cor, alpha, FPS real, GPU/RAM, comparação baseline e sem flashes por padrão.

**Fonte primária de referência:** https://docs.blender.org/manual/en/latest/animation/index.html. (A referência é técnica, não comprova implementação ou licença de integração.)

### A17 — FOTRIZ
Novo conceito: fábrica de conjuntos inteiros de motores em séries; múltiplas esteiras independentes e dependentes, convergência tipada, candidatas e teste comparativo. Priorizar extensão/modularização do MOTRIZ sem duplicar a própria fábrica. Consulte [arquitetura FOTRIZ R1](FOTRIZ/FOTRIZ-ARQUITETURA-R1.md), que contém telas, contratos, persistência, DAG, orçamento, lógica concreta e plano por fases.

## 2. Mapa de convergência do ecossistema
```mermaid
flowchart LR
  B[BIM / trio de proatividade] --> P[RIP: desenvolvimento autorizado]
  P --> M[MOTRIZ: motores e evidência]
  M --> F[FOTRIZ: receitas em série/conjuntos]
  M --> S[competências de imagem/vetor/gesto]
  S --> G[PLAYER / FOTON / CIS / COMPOSITOR]
  M --> R[competências civis de CAD e simulação]
  R --> E[ECONSTRUTOR / FCONSTRUTOR / EDIFICA]
  M --> D[regras, dados e explicações]
  D --> H[FINANCEIRO / IMPOSTOS]
  B --> V[gestão de sessão e investigação]
  V --> A[DETETIVE / NexSQL / MÃOS / Olho de Deus]
  G --> Q[prova independente e rollback]
  E --> Q
  H --> Q
  A --> Q
  F --> Q
```
Reutilização sugerida, não integração demonstrada. Programas especialistas mantêm suas bases; somente artefatos e contratos autorizados atravessam a fronteira.

## 3. Sequência sugerida quando a fila liberar
- Primeiro: classificar lacuna e auditar motor existente para cada ideia. FINANCEIRO/IMPOSTOS, gestor de sessão, ferramentas visuais e competências independentes têm caminhos de prova pequenos.
- Segundo: integração de bancadas PLAYER/visuais e FOTRIZ; provas de interfaces e dependências. Priorizar simples, sem novas duplicações.
- Terceiro: percepção, interação autorizada, DETETIVE/Meta4 e Olho de Deus somente em fixtures; limitar coleta e segredos.
- Quarto: ECONSTRUTOR, FCONSTRUTOR, EDIFICA em simulação civil; revisão profissional quando uso real for envolvido.
- Arquiteturas gerenciais e execução simultânea: evoluir BIM/PLAYER existente e medir ganhos de concorrência; preservar estados e dados.

## 4. Revisão
24 entradas padronizadas: seis ideias iniciais; BIM V3; dez itens numerados do adendo futuro; seis adendos seguintes; FOTRIZ nova. Nenhuma ideia antiga removida ou renumerada, nenhuma nova instalação. O SINAPSE é plano separado, não foi incorporado automaticamente à lista. As ideias permanecem em fila futura até decisão de Douglas.
