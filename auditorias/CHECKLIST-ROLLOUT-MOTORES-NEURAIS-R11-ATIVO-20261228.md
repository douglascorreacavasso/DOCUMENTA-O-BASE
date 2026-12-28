# Checklist ativo — revisão R11

28/12/2026, 13h14 BRT. Por decisão explícita de Douglas, Arquiteto Infinity, Studio Games e Estúdio Xodó (Studio-XODO) foram retirados permanentemente. O aplicativo XODÓ V7 R39B não é o Estúdio Xodó e não foi excluído. PLAYER permanece como único projeto de estúdio/plataforma para criação de jogos. Registros de auditoria anteriores não foram apagados. Este checklist substitui R10 para o trabalho ativo, mantém IDs originais e contém 95 registros (11 aprovações históricas em escopos restritos, 84 não marcados, incluindo bloqueios e outros excluídos preexistentes). Não assumir 95 redes neurais ou metas ativas equivalentes; integrações CAIN R24 em partida fria não criam novos ✓.

- [x] ✓ 01. **PLAYER---criar-jogos** [N] — **Candidato de integração R4.6.1 PASS**, v5.45.5-cognitive-qa.4.1-four-factories, EXE SHA-256 `28e2c46b230932d0d4f24ad5de5cc40c9ed71ce2df0d8fec573114b88ad6b0cc` (recibo frozen-full-candidate-r461-proof.json). EXE e UI isolados aprovados, quatro Fábricas e fluxos de aprendizado integrados. Persistência: 82 nós, 68 relações, 55 registros de memória, 19 VERIFIED; auditorias Fábricas 4/8/6; controle negativo sem escrever no grafo, rejeição de pin adulterado/rota obsoleta antes da execução, sem recibos falsos, repetição idempotente. Modelo próprio consultivo, modelActiveForExecution=False; não alegar execução neural autônoma. R46 benchmark n=12: ganho 14,76% nas repetidas frente a warm; R461 n=4: repetidas 8,8% mais lentas; ganho não universal. **Não instalado na versão estável, não promovido ao ambiente definitivo; não equivale à homologação da Masmorra.** Documentação candidata publicada: [PLAYER R461](https://github.com/douglascorreacavasso/PLAYER---criar-jogos/tree/candidate/player-four-factories-r461-20261225/experiencias/player-four-factories-r461-20261225) e [contrato portátil DOCUMENTAÇÃO BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/c3be6adefb425d887b31b18280c29683b2a52a52/programas/PLAYER/R461-quatro-fabricas-20261225/PORTABLE-CONTRACT.json). Prova separada de UI: PLAYER estável 5.45.4 recebeu somente dados de visualização (72 nós/175 arestas, neuralFlag=False), hashes dos componentes protegidos e dados do usuário preservados, DLL/jogo intocados; não houve promoção do motor cognitivo. Próximo: ORFEU #2; preservar este candidato e medir regressão por objetivo.

- [x] ✓ 02. **ORFEU** [N/I/P] — **Candidato R1.1 PASS na QA isolada**: Flask 93/79 verificações, 2.155 histórico de fonte e 505 novas referências preservados; mesma rota HTTP p50 n=6, primeira 85,75% mais rápida, repetição com novo ID 95,47% mais rápida; cache antigo do mesmo ID ainda mais rápido. 8 nós/14 relações/15 jobs, seis fatos/trace exatos, guardas de fonte/modelo/Fábrica obsoletos, cognição 3D consultiva por cobertura/peso (não embedding neural); MLP vocal separado e consultivo. UI health 5/5. Atalho local de avaliação ORFEU Cognitivo R1.1 depende do ambiente Python ORFEU existente; estável preservado, sem promoção. [ORFEU candidata](https://github.com/douglascorreacavasso/ORFEU/tree/candidate/orfeu-cognitive-r11-20261225) · [DOCUMENTAÇÃO BASE commit](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/a753a19914606598d539ec539b7ef30adf18da9a). Próximo #3 MRC.

- [ ] 03. **MRC** [N] — **Reprovado; auditoria causal encerrada, não promovido.** R1 25/26 e R2 32/33: native oracle 82/82 + 186/186, quatro Fábricas, pulsos, grafo XYZ/peso, 4 composições e 24 warm; MLP R1 ganho 3,57% <5%, R2 1,12% pior que legado (2/4 famílias inferiores), pesos congelados e rejeitados. R3 24/25: 24/24 reaproveitamento de recibo exact sem recálculo, zero new native, persistência e contraprovas, mas p50 5,78ms vs native own repeat 2,09ms. R4 19/20: 24/24 admissão e 24 pares HTTP original /api/run + /api/results, sem importar sidecar na repetição, audit.sqlite byte-idêntico, 1 composição real; não-regressão pré-registrada falhou (+10,0125% p50, +47,1164% p95). Mesma rota nativa não permite atribuir variação causal à cognição. R1–R4 preservados, nenhum peso promovido, não reprocessar 15.200 registros originais. [Candidato MRC e provas](https://github.com/douglascorreacavasso/MRC/tree/f11939812ac8502b9cd3b5b374b7745832f4ce6c/experiencias/mrc-portable-cognitive-r1-r4-20261225) · [DOCUMENTAÇÃO BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/f6eadf664b731f01b758c5d2122752ec2ff58763/programas/MRC/R1-R4-cognicao-portatil-20261225/README.md). Auditoria causal posterior confirmou que a repetição percorre a mesma rota nativa somente leitura, sem overhead de escrita. R5 não se justifica pela evidência atual. [Auditoria própria](https://github.com/douglascorreacavasso/MRC/commit/c2ac21c72572ae72edaf56eaa0a17ad6e4284922) · [BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/497f653e3a6d332995f7efbe81eeef9845292396). Não retunar/repetir R1–R4 nem afirmar aceleração ou previsão lotérica; reabrir somente com evidência material nova.

- [ ] 04. **CAIN-Studio** [N] — **Parcial/negativo; integração experimental encerrada sem ✓.** R1: 53 verificações e 6 holdouts nativos, gate de velocidade frente a comparador forte falhou. [R1](https://github.com/douglascorreacavasso/CAIN-Studio/commit/ca55d726). R2: treino nativo real em pesos novos isolados; 5/6 gates, 48 ensaios A27/B25/C26, BCE .69203→.67711, p50 melhor mas p95 pior; não demonstra ganho global nem autoriza promoção. Pesos candidatos preservados localmente, Alpha14 ausente não reconstruído. [R2 candidato](https://github.com/douglascorreacavasso/CAIN-Studio/tree/candidate/cain-studio-cognitive-r2-20261225/experimentos/cognitive-r2-20261225) (fe017b1) · [BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/9d744ab95a9e6004385ebeb93bdcdafed06d0e42). CAIN original intacto; reabrir somente com evidência material nova ou direção do usuário.

- [x] ✓ 05. **RIP-STUDIO-Planejamento-da-arquitetura-unificada** [N] — **Candidato R1 PASS no escopo de fluxo sintético nativo + GUI real Edge Windows**. Base 0.2.0-alpha.1 (86cbb133d), 21/21 núcleo, 24/24 oráculos nativos, 31 scripts regressão nativa exit0, 12/12 recibos exatos sem nova execução. Quatro fábricas originais R461 reais, grafo XYZ estrutural ponderado (não embedding), 16 nós/16 relações, grafo legado 19/18/16 eventos preservado; composição tipada nova executada (5 e 14). MLP novo 20/20 holdout empatou regra forte, consultivo congelado não ativo; RAG Ollama não homologado. Reaproveitamento P50 6,976ms vs nova admissão 354,3189ms (98,03%, n12), não vs C.execute direto ~0,005919ms. Edge 159 real 6/6, botão nativo 2×3=6 antes/depois, HTTP200 quatro fábricas, reinício mesma prova/mesmo hash memória sem recomputação, zero erros JS. Fonte candidata SHA43d7d801… idêntica; launcher local separado de avaliação RIP Studio Cognitivo R1 (sintaxe verificada, não aberto); sem EXE Electron/instalação final. [RIP R1 código e evidências](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/tree/c4794fec50874d4085b4d7dce889a7ab7fe26735/experiencias/rip-cognitive-r1-20261225) · [DOCUMENTAÇÃO BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/7b4945ff8dfadcaa06a62780f607898122bf888f/programas/RIP-Studio/R1-cognicao-portatil-20261225/README.md). Próximos: EXE Electron real, responsividade compacta e RAG local verificável caso autorizado. Não promover stable.

- [x] ✓ 06. **MOTRIZ-Fabrica-de-Motores** [N] — **Candidato R2.1 PASS** baseado laboratório neural nativo 0.4.0-lab.neural.1 f99cc735…, 28/28 principais +19/19 adversariais +3/3 NN, 161 recibos sintéticos benignos (80 positivos/80 negativos/1 desconhecido), 100 backprop MLP12, 40 holdout separados Brier 0,231739 vs 0,25 (7,30% ganho restrito); modelo consultivo, não autorização de versão. 50 nós positivos e 1.100 enlaces de compatibilidade; quatro Fábricas exatas, fila/persistência/lease/contratos/negativos, XYZ ponderado, composição só proposta. Repetição mesma auditoria 24,42× versus nova auditoria, não consulta simples nativa. Dez tabelas nativas preservadas, nenhuma execução de motor, registros 610/680 reais não acessados/alterados, estabilidade 0.4.0/fusão 0.5.1 intactas. [MOTRIZ R2.1](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/tree/79a60098772963e2473799b1d85ca7bf39f83507) · [DOCUMENTAÇÃO BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/68e2c81a0c37cc7566c8e73fd82391e13baead24/programas/MOTRIZ/R2-1-cognitivo-20261225/README.md). Não é execução/autonomia geral.

- [ ] 07. **New-API** [N/P condicional] — **Candidato parcial de contratos nativos**, grafo estatístico beta-smoothed no source 0fd4c590…, NN integrado não confirmado; MLP histórico separado 37/40 vs regra 40/40. 9+3 gates e 35 regressões da adaptação, WAL FULL −68,55% warm, porém ainda mais lento que nativo raw. [New API contratos R461](https://github.com/douglascorreacavasso/New-API/tree/faf3a1b6ecbf209e5ac764c9ad47c311292f7443/experiencias/r461-native-contracts). Preservar API determinística e status condicional; não confundir grafo estatístico com NN.

- [x] ✓ 08. **CROMAVÉU Studio** [N/C] — **Candidato R461B PASS** no escopo homologado, 45+7+12+96=160 verificações aprovadas; warm 40,1% mais rápido que cold candidato, NN 5/12 empatou comparador, sem alegar ganho neural. Original preservado. [DOCUMENTAÇÃO BASE CROMAVÉU R461B](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/tree/b70dc33f615ab55da5282cf06f34ab4c826aef23/CROMAVEU/R461B-20261225). Histórico neural R1 0/5 e R2 4/5, 100k independentes; não confundir integração com beleza ou homologação visual pelo usuário.

- [ ] 09. **EMOTION** [I/P] — **Parcial R462, inferência real de FaceLandmarker em desenhos sintéticos.** R461 preservado (128+19 verificações); SDK MediaPipe e modelo local adquiridos, 24 chamadas reais CPU/WASM (20 no teste +4 auditoria), 6/6 mapeamentos positivos browser/Node idênticos e quatro controles abstidos antes do grafo; 6 jobs/30 pulsos/6 preflights, três relações/assertions DEV, zero holdout no grafo e zero replay. Tentativa de script injetado por produto de segurança web local foi bloqueada; nenhum HTTP externo permitido, mas gate de zero tentativas falhou. Não alterar produto de segurança. Não representa emoção real, identificação, personalidade ou precisão humana, nem instalação estável. [EMOTION R462](https://github.com/douglascorreacavasso/EMOTION/blob/fa901ae09a99d2555693fcc8729347d03cf3e590/experimentos/r462-mediapipe-synthetic/README.md) · [BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/ec7e6386ccf262b892f6df85acc1bafd7af37222/programas/EMOTION/R462-mediapipe-sintetico-20261225/README.md).

- [x] ✓ 10. **OCROTA** [I/N] — **Candidato R461 R2 PASS EN no escopo nativo**, 146+57+2 verificações, 40/40 nativos, 12 holdouts, 36 inferências vs40 baseline, 4 composições reutilizadas e warm 38,75× vs mesma tarefa nativa. Eng LSTM próprio real, PyTorch ausente, sem retreinamento nem inferência Depth Anything homologada. [OCROTA R2](https://github.com/douglascorreacavasso/OCROTA/tree/a2d3ef631ac46530b3382104355db3f2f6a1de21) · [BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/e41b5ecebd41cc9bde39abe2097d1ed697196cd4). R3 PT parcial 3/4 holdout (VÔO→vôo), não promover PT; [R3](https://github.com/douglascorreacavasso/OCROTA/commit/47ab01521e2a4f2f7edbe8e1066a3c80936b8d2b). R2 EN ✓ permanece; não instalação definitiva.

- [x] ✓ 11. **VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes** [I] — **R461 PASS somente profundidade relativa estática sintética civil.** Native Depth Anything V2 Small HF Apache-2.0, modelo oficial exato, CPU2; piloto 8/8 e candidato 9/9 gates +15/15 negativos +3/3 regressões, 15 forwards reais, 6/6 arrays byte-idênticos ao nativo, três treino/três holdout, 3 nós/3 enlaces, 6 recibos positivos/3 holdout separados, 3/3 fresh e cache exato; reinício zero inferência, job interrompido sem replay. Cache P50 65,78ms vs nativo 581,28ms (88,68% menor mesmo trabalho), frio 766,33ms, fresh 730,85ms (inferência nova mais lenta). Zero rede/treino, pesos intactos. **DETR/GUI, medida métrica, câmera, robótica, controle, pessoas, rastreamento e armas não homologados/não testados.** R1 ROI estática não neural preservada (11/11,24/24). [Candidato VOTRA R461](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/tree/5443763010ef426505615077bf9580ca5065ca70/experiencias/votra-r461-static-relative-depth-20261225) · [BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/3876c2151ae2e859d453e9501f661300615532f0/programas/VOTRA/R461-static-relative-depth-20261225/README.md). Sem promoção.

- [ ] 12. **HEM---HIPNOSE-E-MEDITACAO** [I] — **Parcial; Piper real encontrado e testado, integração TTS não aprovada.** R461 preferência 84 recibos/60.026 asserções preservados. Modelo Faber stock exato e runtime Piper local confirmado, uma chamada real nativa e WAV neutro válido; 6/8 critérios, avaliação textual secundária Whisper WER42,86% (não prova erro fonético definitivo), uma tentativa socket bloqueada falhou gate zero tentativas. XTTS indisponível; não repetir/retunar amostra, não alegar voz pessoal/clone, uso clínico ou ✓ neural. Fonte/pesos intactos; zero download, treino/promoção, sem mídia publicada. [HEM parcial R461](https://github.com/douglascorreacavasso/HEM---HIPNOSE-E-MEDITACAO/tree/candidate/hem-r461-preference-20261225/experimentos/r461-preference) · [Prova Piper negativa](https://github.com/douglascorreacavasso/HEM---HIPNOSE-E-MEDITACAO/tree/096025d527a58ae9feb444bf8653ecbf3be9a07c/experimentos/piper-native-neutral-negative-20261225) · [BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/6e897abe72550c26ba0ce5e271c26aee47d34475/programas/HEM/Piper-native-neutral-20261225/README.md).

- [ ] 14. **ON-RIA-Motor-de-Imagina-o-Preditiva** [N/D] — doc V0.2 5 MLP 4800 transições, MAE sintética, cobertura 86.68% abaixo90%; fonte histórica não localizada Próximo: imaginação e mundo aprendido; teste de mapas inéditos.

- [ ] 15. **MORFOG-NESE-Laborat-rio-de-Vida-Artificial** [N/D] — doc V0.6/0.7 NCA MLP25→12→1, 106→20→1; lesão difícil reprovada; archive source não localizado Próximo: vida artificial: evolução e regeneração com controle e holdout de formas.

- [x] ✓ 16. **ESCRIBA** [I/P] — **Candidato OCR PT R461 PASS** no escopo de texto impresso sintético com Tesseract LSTM pré-treinado real (não treina pesos de terceiros); 40+7 testes, 14/14 warm CER0, P50 −37,1% vs cold; teste de regressão fonte DejaVuSans ausente, fixture alternativa Arial passa. Original preservado; não é scanner de livro real, HTR cursiva ou tradução homologada. [ESCRIBA OCR PT](https://github.com/douglascorreacavasso/ESCRIBA/tree/f681d76a0c459059050153fb0e2ec2a4fb480e6d/experimentos/r461-ocr-portugues-20261225) · [BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/4c22036a50cb23eb362c93522ed36ea80254f685).

- [ ] 17. **-RIS-Motor-de-Segmenta-o-e-Aten-o-Visual** [I/U CONDICIONAL] — SAM2 opcional, modelo e dependências ausentes; V0.6/88 testes CPU e OTA PR4 não comprovam runtime neural ativo. Sem ✓; análise segmentação civil preservada.

- [ ] 18. **MIMESIS** [D/I CONDICIONAL] — apenas staging COLMAP encontrado, ZIP integral ausente. TSDF/SGBM não demonstram inferência neural ativa. Recuperar fonte integral exact antes de homologar.

- [ ] 19. **MCRF---padr-es-de-dados-menores** [P] — BANCADA_TECNICA/mrcf_tecnico.py no candidato source declara `aprendizado_neural=False`; grafo_aprendizado.py sem MLP; 1.2.0 blocos/1.1.0 candidatos locais, experiências R10–18; neural não ativo Próximo: micropadrões; comparador forte e dados próprios; não prometer sorteio. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 20. **BIM---o-Jarvis** [P/I CONDICIONAL] — R22 local v3: cognitive_bridge.py, r12b_factories.py, experience_r16.py feedback segregado weights_changed=False; planner_r16.py heurística. Código neural opcional explícito encontrado na auditoria, modelo/dependência ainda ausentes. R17 34/34 integração, R15 zero chamadas modelo/alteração pesos; estável0.1.0. Não marcar ✓ neural.

- [ ] 21. **MNEMOS-Motor-de-Aprendizado-Cont-nuo** [P] — 0.6.0 SQLite/SGD, histórico doc declara sem treinamento neural; River/Deep River/Avalanche candidatos Próximo: memória e transferência com holdout por receptor; não mesclar pesos. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 22. **MEGA-SENA** [P] — histórico usuário RF/SGD/LSTM PyTorch, repositório atual README genérico; confirmar fonte e versão antes da migração Próximo: pesquisa probabilística temporal; zero promessa de prever sorteio. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 23. **XOD-** [P] — README PROGRAMA aprendizado ligado a grafo, local0.1.0; pesos neurais não provados Próximo: agente de jogo e comportamento virtual, dados separados de NERAEL. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 25. **nerael-jogo-esferas** [X/P] — js/aprendizado.js score/recompensa par e pesos/uso/energia, não NN; jogo explicitamente separado da IA NERAEL e fora desta migração, preservado. Não acessar IA privada.

- [ ] 26. **NexSQL** [P] — README Caso010/020/024/032 estratégias, classificador, receitas; não provado neural Próximo: investigação de consultas/estratégias; nunca operar DB além autorização. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 27. **ORIGAMI** [P] — README banco_origami.json aprende, local0.1.1; prova cache PRISMA independente; neural não confirmado Próximo: dobras, moldes e aprendizado local com integridade geométrica. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 28. **ARTEZAO** [P] — README checkpoints de grafo e projetos; candidatos P1–P10 local, rede não provada Próximo: artesanato: técnicas, materiais e ações, não clonar ativos protegidos. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 29. **TARO** [P] — README núcleo portátil/grafo, pulsos e padrão relacional; local1.0.0 Próximo: estudo simbólico, sem promessas preditivas. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 30. **ASTRAL** [P] — commit e9b6c11 grafo de aprendizado com MNEMOS, local instalado; neural não provado Próximo: organização de mapas/perfis; sem inferência científica de personalidade. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 31. **CCS---CRIA-CHAT-STUDIO-V12.3** [P] — instalado app-0.12.21/PROGRAMA_V1/studio_feedback.py learn salva pares rótulo/pergunta; studio_growth.py train expande frases, testes incluem treino; grafo.py. Regras/heurística, não rede neural nessas rotas Próximo: conversas, generalização e API nativa, credenciais isoladas. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [x] ✓ 32. **CIS** [I/P] — **R2 PASS FSRCNN_x2/x4 real, super-resolução geométrica sintética.** canonical9ce3f8a7…, 161/161 +47/47; 28/28 BGR byte a byte igual cadeia nativa, DNN independente equivale interior com tolerância de 0,51 luminância (bordas divergem). 36 inferências baseline/32 candidato; quatro passos de composição reaproveitados, 28 recibos, 16 passos aprendidos, 8 nós/4 relações, holdout separado. Repetição auditada p50 1,7779ms vs nativa24,4990ms (13,78×), nova admissão48,7551ms mais lenta; não acelera inferência fria. FSRCNN melhor que bicúbico 11/28, bicúbico 17/28; não demonstra superioridade estética. Pesos/source originais intactos; controles DOM e mineração/design não homologados por esta prova. [CIS R2](https://github.com/douglascorreacavasso/CIS/blob/a0180470b626af6213072f748068fb13a405e478/documentos/cognitive-r2/README.md). Sem promoção.

- [ ] 33. **FOTON-Studio-Est-dio-de-Efeitos-e-Mimetismo-Fotogr-fico** [P] — README blob27c9bd33, grafo interno adaptativo, OpenCV/scikit-image; local0.10.0 e QA3146 candidato; rede/treino próprio não provado Próximo: efeitos e mimetismo fotográfico. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [x] ✓ 34. **OTA** [I/P] — **R461 PASS somente profundidade relativa estática sintética civil.** Main55d09ce, MonocularDepth.predict real; mesmo modelo VOTRA exato reutilizado (zero download), CPU2, piloto 7/7, candidato 9/9 gates +18/18 negativos +3/3 regressões, 15 forwards em duas instâncias nativas independentes; 6/6 arrays byte-idênticos ao nativo, três treino/três holdout. Grafo3 nós/3 enlaces, seis positivos/três holdout separados,3/3 fresh e cache exato, novo processo zero loads/forwards, mesma memória. Cache P50 67,81ms vs nativo511,66ms (86,75% menor mesmo trabalho); frio788,79ms, fresh702,49ms, inferência fresca mais lenta. Zero rede/treino, pesos/source intactos. **SegFormer/GUI, métrica, câmera, pessoas, rastreamento, uso robótico, controle e armas fora do escopo.** [OTA R461](https://github.com/douglascorreacavasso/OTA/tree/ae17c625488a159bf148d43a6ea95bf27bfb34ec/experiencias/ota-r461-static-relative-depth-20261225) · [BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/476a0670bc44c74fd8e2638d171351dabfb78c3e/programas/OTA/R461-static-relative-depth-20261225/README.md). Sem promoção.

- [ ] 35. **SCAN3D** [P] — 20 arquivos núcleo recuperados; motor externo possível, neural não confirmado Próximo: reconstrução espacial; calibração e malha. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 36. **Mesa3D** [P] — README aprendizado/mimetismo, integração NERAEL opcional; instalado, sem prova rede Próximo: impressão/fatiamento, ensaio geométrico e não operação física sem validação. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 37. **ROBOFICINA** [P/U] — instalado0.3.0, catálogos/juntas/SoftLab; auditoria restrita, partes técnicas inseguras não inspecionadas. Não concluir presença/ausência neural nesse escopo. Apenas robótica civil autorizada.

- [ ] 38. **Pesquisador** [P] — commit c5053584 preserva pesquisas e aprendizado; fonte rede não encontrada Próximo: busca, deduplicação, qualidade das fontes. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 39. **F-brica-de-Receitas** [P] — V35.0.0 síntese e exemplos, composições e grafos; sem LLM e sem integração automática Próximo: fonte canônica de receita; não duplicar motor. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 40. **F-brica-de-Regras** [P] — MRE31.6.0, commit e0c74410 grafo; inferência relacional não garante neural Próximo: fonte canônica de condições/ações; regras por domínio. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 41. **Fabrica_Metacognicao** [P] — MMC31.3.3, memória opcional e inspeção; neural não provado Próximo: fonte canônica de avaliação de estratégias. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 42. **FABRICA_DE_FORMULAS** [P] — V2.4.4; hipótese e validação matemática; método de pesos não verificado Próximo: fonte canônica de fórmulas; equivalência numérica. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 43. **Neurobica** [P] — dificuldade adaptativa por resposta, local0.1.0; não evidência de rede neural Próximo: treino cognitivo não diagnóstico clínico. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 44. **S3D---Simula-3D** [P] — commit542ea70 planejamento por grafo; rede não confirmada Próximo: simulação civil de técnicas; preservar resultados analíticos. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 45. **Marketron** [P/U] — README API/motores; Megazord local testado; rede própria não confirmada Próximo: marketing, campanhas consentidas, testes privados. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 47. **ARGOS-Investigador-e-Testador-de-Mundos-Virtuais** [P/U] — núcleo0.4,7/7 testes, sem prova de rede Próximo: teste de mundos, contraprovas. | Auditoria R8: fonte elegível não localizada; documentação não substitui código.

- [ ] 48. **HEUREKA-Motor-de-Descoberta-Cient-fica** [P/U] — ficha protocolo/holdout, BoTorch candidato; não comprova NN Próximo: descoberta/refutação e experimentos. | Auditoria R8: fonte elegível não localizada; documentação não substitui código.

- [ ] 49. **G-NESIS-Motor-de-Evolu-o-Criativa** [P] — V0.7 backend PyTorch cálculo físico, DE; uso de torch ≠ rede neural Próximo: evolução de candidatos funcionais. | Auditoria R8: fonte elegível não localizada; documentação não substitui código.

- [ ] 50. **CIN-TICA-Motor-Universal-de-Movimento-e-F-sica** [P/U] — doc física e integração MNEMOS pretendida; neural não verificado Próximo: movimento/colisão simulação civil. | Auditoria R8: fonte elegível não localizada; documentação não substitui código.

- [ ] 51. **MERE-Motor-de-Engenharia-Rob-tica-Evolutiva** [P/U] — doc Dédalo V0.5 IK/coevolução; partes técnicas inseguras não inspecionadas, rede não verificada. Apenas simulação/engenharia civil segura.

- [ ] 52. **PR-XIS-Motor-de-Manipula-o-e-Aprendizado-Motor** [P] — doc memória rotas exatas SQLite, warm start -15.55%; explicitamente sem neural Próximo: manipulação civil, integração com rota/cena. | Auditoria R8: fonte elegível não localizada; documentação não substitui código.

- [ ] 53. **LABORATORIO_ESOTERICO** [P] — SQLite fallback GEP, treinamentos/estatística; não prova neural Próximo: estudo cultural, não afirmar paranormalidade. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 54. **BOLSA-DE-VALORES** [P/U] — acervo pesquisa, PREGÃO operacional distinto; rede não verificada Próximo: pesquisa estatística, não trading automático. | Auditoria R8: nenhuma NN nova verificada na fonte rastreada, não prova ausência absoluta.

- [ ] 55. **PRISMA Render Studio / Render** [P/U] — Doc base R4/R5 cache e reuse real, 28 verificações sem recodificação; 100 APNG histórico restaurados em store candidato, não prova NN Próximo: render e reutilização por hash; não rerenderizar por 'aprendizado'. | Auditoria R8: histórico/documentação ou componente não independente; não contar NN nova.

- [ ] 56. **Integrador das 4 Fábricas / TRIÂNGULO** [P/U] — índice imagens INV; pasta local de TRIÂNGULO; não ler NERAEL; fonte/NN independente não confirmado Próximo: compor fábricas canônicas, verificar interfaces e dependências. | Auditoria R8: histórico/documentação ou componente não independente; não contar NN nova.

- [ ] 57. **ATLAS** [D/P] — DOCUMENTAÇÃO BASE ATLAS.md blob c19d3cd7 histórico sem treino; fonte original não localizada Próximo: descoberta/planejamento de projetos. | Auditoria R8: histórico/documentação ou componente não independente; não contar NN nova.

- [ ] 58. **HEFESTO** [D/P] — HEFESTO.md blob ee5667dd histórico SQLite sem treino autônomo, fonte local não publicada Próximo: modelagem CAD civil e critérios geométricos. | Auditoria R8: histórico/documentação ou componente não independente; não contar NN nova.

- [ ] 59. **MATÉRIA** [D/P] — MATERIA.md blob 6fc73299 simulação científica/memória, não NN confirmado Próximo: propriedades físicas e materiais civis. | Auditoria R8: histórico/documentação ou componente não independente; não contar NN nova.

- [ ] 60. **MERCÚRIO** [D/P] — MERCURIO.md blob dda321b2 comparação benchmark, aprendizagem automática ausente Próximo: dados comerciais e identidade de itens. | Auditoria R8: histórico/documentação ou componente não independente; não contar NN nova.

- [ ] 61. **ÂNIMA** [D/P] — ANIMA...md blob1e0e6c8e; skinning CPU e testes, treino não validado Próximo: rigging e animação; separar pesos skinning de NN. | Auditoria R8: histórico/documentação ou componente não independente; não contar NN nova.

- [ ] 62. **ÁGORA** [D/P] — AGORA.md blob38508d19 crença heurística sem treino ML, grafo2D; alpha0.5 local Próximo: simulação econômica fictícia. | Auditoria R8: histórico/documentação ou componente não independente; não contar NN nova.

- [ ] 63. **TÊMIS** [D/P] — TEMIS.md blob 0a738b3c probabilístico/árvore lógica; scikit-learn não garante NN Próximo: risco e pesquisa, sem execução financeira. | Auditoria R8: histórico/documentação ou componente não independente; não contar NN nova.

- [ ] 64. **CERBERUS** [D/P] — CERBERUS.md blob8a9a9d8a vigilância/resistência/integridade, módulos não neurais comprovados Próximo: validação e regressão independente. | Auditoria R8: histórico/documentação ou componente não independente; não contar NN nova.

- [ ] 65. **OS---OLHA-SONAR** [U] — README projeto percepção acústica; sem fonte de treino neural verificada Próximo: sonar civil, erro físico/calibração. | Auditoria R8: grafo/heurística/experiência sem NN nova comprovada.

- [ ] 66. **Marketron---Marketing-automatizado-por-m-ltiplos-motores** [U] — homônimo histórico, README não disponível; não duplicar Marketron ativo Próximo: reconciliar identidade antes de migrar. | Auditoria R8: fonte/identidade não resolvida; não reconstruir por suposição.

- [ ] 67. **Analista-de-Marketing** [U] — ficha comparativa de criativos candidato; rede própria não provada Próximo: análise, métricas de campanhas. | Auditoria R8: grafo/heurística/experiência sem NN nova comprovada.

- [ ] 68. **Criador-de-Conte-do-de-Marketing** [U] — ficha/módulos, sem treino verificado Próximo: criação de conteúdo. | Auditoria R8: grafo/heurística/experiência sem NN nova comprovada.

- [ ] 69. **Pesquisador-de-Marketing** [U] — README disponível sem demonstração rede Próximo: pesquisa e fontes. | Auditoria R8: grafo/heurística/experiência sem NN nova comprovada.

- [ ] 70. **Publicador-de-Marketing** [U] — README disponível sem demonstração rede Próximo: publicação consentida, não decisão automática. | Auditoria R8: grafo/heurística/experiência sem NN nova comprovada.

- [ ] 71. **VA---Vendedor-Assistente** [U] — protótipo, sem rede comprovada Próximo: vendas e comunicação autorizada. | Auditoria R8: grafo/heurística/experiência sem NN nova comprovada.

- [ ] 72. **VID-A-criar-v-deos** [I/U CONDICIONAL] — CLIP QA opcional, modelo/dependências ausentes; pipeline não prova inferência real. Somente vídeo próprio/autorizado.

- [ ] 73. **BAIXAR-VIDEOS** [P] — logistic SGD verificado, não MLP; pipeline/extension de mídia autorizada. Não confundir classificador linear com rede própria.

- [x] ✓ 74. **GRAVA-TELA** [I] — **R461 R1.1 PASS transcrição WAV/SRT de frases neutras sintéticas, Whisper CPU offline real.** Piloto8/8; R1 negativo preservado por timestamps acima da duração física; R1.1 corrige somente limite temporal com início válido, registra original/corrigido, sem alterar texto. 9/9 gates +21/21 negativos +4/4 regressões; 15 inferências reais, 6/6 bruto idêntico ao nativo, três treino/três holdout, WER holdout 2/22=9,09% igual baseline; uma nova contraprova temporal corrigida. 3 nós/3 enlaces, seis positivos/três holdout separados,3/3 fresh e cache, novo processo zero inferência, job interrompido sem replay. Cache P50 98,16ms vs nativo1113,52ms (91,18% menor mesmo trabalho); frio1339,07ms, fresh1300,89ms (inferência nova não acelerou). Sem gravação desktop, áudio pessoal, mídia existente, treino/alteração pesos ou instalação. [GRAVA-TELA R1.1](https://github.com/douglascorreacavasso/GRAVA-TELA/tree/f30d35bded1d8051cc02a1ac9124fae9c4dc7ea4/experimentos/r461-native-whisper) · [BASE](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/8ed4f5dbe3b97f6b9d221702fda6521bc614e0c1/programas/GRAVA-TELA/R461-native-whisper-20261225/README.md). Sem homologação GUI ou MP4.

- [ ] 75. **CMP---Conexao-multi-plataformas** [U] — conector; sem rede própria comprovada Próximo: sincronização e contratos. | Auditoria R8: grafo/heurística/experiência sem NN nova comprovada.

- [ ] 76. **RIP---replica-imagem-programas** [U] — RIP original preservado; RIP Studio é independente Próximo: clonar apenas material próprio/permitido. | Auditoria R8: fonte/identidade não resolvida; não reconstruir por suposição.

- [ ] 77. **TRAZ-O-MORTO-Recupera-o-Inteligente-de-Dados** [P] — fonte dev/fundacao-01 localizada, não treino neural provado; recuperação autorizada, preservar dados.

- [ ] 78. **Feiti-o-Guiado** [I/U CONDICIONAL] — clips TTS opcionais, modelo/runtime ausentes; guia simbólico não comprova NN, sem ✓.

- [ ] 79. **PREG-O** [U] — simulador operacional, fonte de peso não verificada Próximo: pesquisa/ensaio; não execução financeira. | Auditoria R8: grafo/heurística/experiência sem NN nova comprovada.

- [ ] 80. **JOGO-Amor-explosivo** [U] — jogo legado, neural não encontrado nos docs Próximo: não migrar sem necessidade funcional. | Auditoria R8: grafo/heurística/experiência sem NN nova comprovada.

- [ ] 81. **Backrooms_experimento** [U] — procedural Three.js, não NN Próximo: não migrar sem necessidade funcional. | Auditoria R8: utilitário/procedural; não requer migração NN sem evidência.

- [ ] 82. **SupertrunfoOffline** [U] — jogo de cartas, sem NN Próximo: não migrar sem necessidade funcional. | Auditoria R8: utilitário/procedural; não requer migração NN sem evidência.

- [ ] 83. **MANDALA-MATRIZ-NUMERO** [U] — transformações geométricas, sem NN Próximo: não migrar sem necessidade funcional. | Auditoria R8: utilitário/procedural; não requer migração NN sem evidência.

- [ ] 84. **MANDALAS** [U] — visual fractal, sem NN Próximo: não migrar sem necessidade funcional. | Auditoria R8: utilitário/procedural; não requer migração NN sem evidência.

- [ ] 85. **PONTE Arquivos** [U] — Projeto em DOCUMENTAÇÃO BASE, APK/Receptor 0.2.2; protocolo TLS, 300 emulado; nenhum NN verificado Próximo: transferência e integridade; não precisa treino sem requisito. | Auditoria R8: utilitário/procedural; não requer migração NN sem evidência.

- [ ] 86. **EDIFICA** [D] — ideia/plano do usuário, escaneamento/modelagem/custo; não projeto neural confirmado Próximo: planejamento civil e orçamento com revisão profissional. | Auditoria R8: fonte/identidade não resolvida; não reconstruir por suposição.

- [ ] 87. **PERSUAS** [D/U] — PERSUAS.md blob1252f0e8 grafo/motor pendente, frameworks candidatos Próximo: otimização marketing com consentimento; não tratar candidatos como ativos. | Auditoria R8: grafo/heurística/experiência sem NN nova comprovada.

- [ ] 88. **IMAGINE** [I/U CONDICIONAL] — Diffusers previsto, modelo/runtime ausentes; documentação/pasta local, sem inferência homologada. Geração visual apenas com material autorizado.

- [ ] 89. **ÓRBITA** [D/U] — documentação histórica planejamento, repositório próprio não localizado Próximo: reconciliar identidade antes de qualquer alteração. | Auditoria R8: fonte/identidade não resolvida; não reconstruir por suposição.

- [ ] 90. **HIP** [D/U] — planejamento/identidade em índice, RIP Studio independente; não criar duplicata Próximo: reconciliar identidade antes de migração. | Auditoria R8: fonte/identidade não resolvida; não reconstruir por suposição.

- [ ] 91. **FUSÃO / laboratório-compilador / máquina de integração** [D/U] — expansão registrada, fonte/programa único ainda não identificada Próximo: integração de código/artefatos, não expandir automaticamente. | Auditoria R8: fonte/identidade não resolvida; não reconstruir por suposição.

- [ ] 92. **FORJA original** [D/U] — iniciativa original aguardando lista; sem fonte independente confirmada (não acessar NERAEL) Próximo: preservar; dependência e propósito a confirmar. | Auditoria R8: fonte/identidade não resolvida; não reconstruir por suposição.

- [ ] 93. **MYSITE-1.0** [U] — Acervo histórico 5.1, site; nenhum motor neural próprio comprovado Próximo: não migrar por padrão. | Auditoria R8: utilitário/procedural; não requer migração NN sem evidência.

- [ ] 94. **Clique-Divertido** [U] — índice imagens, jogo/site; rede não comprovada Próximo: fora do lote salvo nova evidência. | Auditoria R8: utilitário/procedural; não requer migração NN sem evidência.

- [ ] 95. **Borboleta-Azul / Fundos-CSS-animados / Receitas-Douglas / EtecladoMusical** [U] — acervo de utilitários/jogos/visual, sem prova de NN Próximo: fora do lote salvo nova evidência. | Auditoria R8: utilitário/procedural; não requer migração NN sem evidência.

- [ ] 96. **CAIN** [X/P] — original finalizado por Douglas; adaptação e grafo heurístico em README; não migrar sem ordem específica Próximo: preservar original, Studio é projeto ativo.

- [ ] 97. **bim-v2-console** [X/U] — antecessor console, sem rede provada Próximo: não duplicar BIM atual.

- [ ] 98. **NERAEL / NERAEL-V21-EXECUTOR / ARCH-NEURAL / LAB histórico / MY_AI** [X] — IA pessoal e versões ancestrais protegidas; não ler fontes privadas, pesos, bancos, históricos nem migrar Próximo: EXCLUÍDO por instrução do usuário; somente projetos independentes.
