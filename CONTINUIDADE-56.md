# Continuidade de desenvolvimento — 56 projetos
Fila independente por repositório, criada em 14/12/2026. Não é registro de 56 conversas ou agentes ativos; é um plano executável com escopo por projeto. Nenhuma tarefa é marcada concluída por mera criação deste arquivo.

## Protocolo de cada rodada
1. Consultar branch ativa, último commit, AGENTS.md/README, testes e mudanças concorrentes. Ler o documento numerado no [índice](INDICE-ATUALIZADO.md) e [protocolo](PROTOCOLO.md).
2. Reproduzir uma falha/oportunidade específica e guardar baseline. Trabalhar em cópia/branch isolada quando possível; manter histórico e versões aprovadas.
3. Aplicar menor melhoria funcional, executar teste direcionado e regressões, e verificar resultados reais. Não inventar prints, ciclos, métricas, hardware ou agentes.
4. Publicar apenas mudança segura e verificada, com commit e relatório; quando não puder testar, registrar limitação e não promover versão estável. Não mexer no cérebro canônico, credenciais, bases privadas, pagamentos, publicação externa ou hardware sem autorização específica.
5. Registrar data, versão antes/depois, teste/comando, resultado, captura real quando disponível, bloqueio, rollback e próxima ação. Atualizar documentação central sem destruir Word anterior.

| Nº | Repositório | Primeira bateria específica | Estado inicial |
|---:|---|---|---|
| 1 | [JOGO-Amor-explosivo](https://github.com/douglascorreacavasso/JOGO-Amor-explosivo) | Reproduzir partidas e colisões; corrigir a primeira falha e preservar pontuação e regras. | Aguardando execução |
| 2 | [Backrooms_experimento](https://github.com/douglascorreacavasso/Backrooms_experimento) | Validar geração procedural, conectividade e colisões; impedir áreas inacessíveis. | Aguardando execução |
| 3 | [bim-v2-console](https://github.com/douglascorreacavasso/bim-v2-console) | Conferir compatibilidade do console legado e fluxo de resposta; não migrar para Jarvis sem contrato. | Aguardando execução |
| 4 | [MEGA-SENA](https://github.com/douglascorreacavasso/MEGA-SENA) | Auditar estatística e vazamento temporal; separar simulação de previsão e impedir garantias fictícias. | Aguardando execução |
| 5 | [MANDALA-MATRIZ-NUMERO](https://github.com/douglascorreacavasso/MANDALA-MATRIZ-NUMERO) | Testar transformação matriz→mandala, determinismo e exportação sem perda. | Aguardando execução |
| 6 | [MANDALAS](https://github.com/douglascorreacavasso/MANDALAS) | Validar fractais, animação e exportação; preservar variantes existentes. | Aguardando execução |
| 7 | [BAIXAR-VIDEOS](https://github.com/douglascorreacavasso/BAIXAR-VIDEOS) | Revisar fila, cancelamento e recuperação de download autorizado; respeitar direitos e acesso. | Aguardando execução |
| 8 | [NERAEL-V21-EXECUTOR](https://github.com/douglascorreacavasso/NERAEL-V21-EXECUTOR) | Verificar testes de execução em laboratório isolado; nunca alterar cérebro canônico, bases ou grafos privados. | Aguardando execução |
| 9 | [SupertrunfoOffline](https://github.com/douglascorreacavasso/SupertrunfoOffline) | Testar baralhos, regras de empate, persistência e jogo offline. | Aguardando execução |
| 10 | [ORIGAMI](https://github.com/douglascorreacavasso/ORIGAMI) | Reproduzir interpenetração durante toda a dobra e z-fighting; preservar geometria rígida e modelos aprovados. | Aguardando execução |
| 11 | [Studio-XODO](https://github.com/douglascorreacavasso/Studio-XODO) | Testar edição e exportação de cômodos, móveis e mecanismos para XODÓ sem quebrar contratos. | Aguardando execução |
| 12 | [XOD-](https://github.com/douglascorreacavasso/XOD-) | Validar integração V5 e corpos nível 4; conferir malhas, articulações, colisões e exportar capturas reais. | Aguardando execução |
| 13 | [Neurobica](https://github.com/douglascorreacavasso/Neurobica) | Reproduzir zoom após erros sucessivos e medir pré-carregamento e FPS das esferas no celular. | Aguardando execução |
| 14 | [nerael-jogo-esferas](https://github.com/douglascorreacavasso/nerael-jogo-esferas) | Validar fusões, evolução e tabuleiro em celular; medir carregamento e persistência offline. | Aguardando execução |
| 15 | [NexSQL](https://github.com/douglascorreacavasso/NexSQL) | Testar Organizar SELECT sem alteração semântica, investigação manual e Aula com dados fictícios. | Aguardando execução |
| 16 | [EMOTION](https://github.com/douglascorreacavasso/EMOTION) | Validar transições de expressões, perfis e renderização LCD; medir fluidez. | Aguardando execução |
| 17 | [CCS---CRIA-CHAT-STUDIO-V12.3](https://github.com/douglascorreacavasso/CCS---CRIA-CHAT-STUDIO-V12.3) | Testar regras do atendimento, dados autorizados e integração com VA sem mensagens externas automáticas. | Aguardando execução |
| 18 | [ARTEZAO](https://github.com/douglascorreacavasso/ARTEZAO) | Comparar tie-dye quadro a quadro, centro fixo, dobras e enrolamento; preservar 17 ateliês. | Aguardando execução |
| 19 | [TARO](https://github.com/douglascorreacavasso/TARO) | Validar PIN, origem correta, biblioteca completa, zoom sem corte e persistência. | Aguardando execução |
| 20 | [ASTRAL](https://github.com/douglascorreacavasso/ASTRAL) | Testar cálculo e apresentação de mapas com referências, distinguir interpretação de fatos. | Aguardando execução |
| 21 | [Mesa3D](https://github.com/douglascorreacavasso/Mesa3D) | Revisar instalador, escala e fila; testar G-code e colisão em simulação, sem acionar hardware. | Aguardando execução |
| 22 | [ESCRIBA](https://github.com/douglascorreacavasso/ESCRIBA) | Validar reconciliação de faces e hipóteses; checkpoints, revisão manual e exportação com evidência. | Aguardando execução |
| 23 | [F-brica-de-Receitas](https://github.com/douglascorreacavasso/F-brica-de-Receitas) | Testar extração de receitas, pré-condições, dependências e reprodução determinística. | Aguardando execução |
| 24 | [F-brica-de-Regras](https://github.com/douglascorreacavasso/F-brica-de-Regras) | Validar condições, conflitos, precedência e regressão de regras. | Aguardando execução |
| 25 | [Fabrica_Metacognicao](https://github.com/douglascorreacavasso/Fabrica_Metacognicao) | Separar treino/validação; testar estratégias de raciocínio com baseline e casos inéditos. | Aguardando execução |
| 26 | [LABORATORIO_ESOTERICO](https://github.com/douglascorreacavasso/LABORATORIO_ESOTERICO) | Validar relações simbólicas, fontes, grafo e exportação; não afirmar efeitos sobrenaturais. | Aguardando execução |
| 27 | [FABRICA_DE_FORMULAS](https://github.com/douglascorreacavasso/FABRICA_DE_FORMULAS) | Testar fórmulas com unidades, domínio, extremos e dados inéditos. | Aguardando execução |
| 28 | [MRC](https://github.com/douglascorreacavasso/MRC) | Validar padrões multimodais com controles negativos, origem, incerteza e ausência de vazamento. | Aguardando execução |
| 29 | [BIM---o-Jarvis](https://github.com/douglascorreacavasso/BIM---o-Jarvis) | Testar pedido→plano→execução→resposta, cancelamento, concorrência e troca de Ollama. | Aguardando execução |
| 30 | [CIS](https://github.com/douglascorreacavasso/CIS) | Testar reconstrução de interface autorizada e comparação visual com referência. | Aguardando execução |
| 31 | [SCAN3D](https://github.com/douglascorreacavasso/SCAN3D) | Validar geometria reconstruída, escala calibrada, malhas e exportação. | Aguardando execução |
| 32 | [Feiti-o-Guiado](https://github.com/douglascorreacavasso/Feiti-o-Guiado) | Revisar navegação, fontes e organização de práticas simbólicas; não prometer eficácia. | Aguardando execução |
| 33 | [HEM---HIPNOSE-E-MEDITACAO](https://github.com/douglascorreacavasso/HEM---HIPNOSE-E-MEDITACAO) | Testar reprodução, biblioteca, recuperação e preferências; evitar alegações clínicas. | Aguardando execução |
| 34 | [S3D---Simula-3D](https://github.com/douglascorreacavasso/S3D---Simula-3D) | Validar módulos de eletrônica/mecânica em simulação, unidades e limites. | Aguardando execução |
| 35 | [ROBOFICINA](https://github.com/douglascorreacavasso/ROBOFICINA) | Testar componentes, simulação e contratos de robótica; sem atuação física automática. | Aguardando execução |
| 36 | [OS---OLHA-SONAR](https://github.com/douglascorreacavasso/OS---OLHA-SONAR) | Validar sonar simulado, calibração, eco, distância e incerteza. | Aguardando execução |
| 37 | [ORFEU](https://github.com/douglascorreacavasso/ORFEU) | Testar matriz de seis amostras autorizadas, áudio/alinhamento e córtex NGB interno; não afirmar clonagem perfeita. | Aguardando execução |
| 38 | [OTA](https://github.com/douglascorreacavasso/OTA) | Testar mudanças de profundidade, relações e mapa com frames alinhados; distinguir incerteza. | Aguardando execução |
| 39 | [OCROTA](https://github.com/douglascorreacavasso/OCROTA) | Testar alinhamento estéreo, medidas e OCR espacial; preservar ausência de metros no monocular. | Aguardando execução |
| 40 | [Pesquisador](https://github.com/douglascorreacavasso/Pesquisador) | Reproduzir interrupção e recuperação de checkpoint sem duplicar histórico. | Aguardando execução |
| 41 | [BOLSA-DE-VALORES](https://github.com/douglascorreacavasso/BOLSA-DE-VALORES) | Auditar origem e séries financeiras; integrar PREGÃO em modo simulação sem ordens. | Aguardando execução |
| 42 | [CMP---Conexao-multi-plataformas](https://github.com/douglascorreacavasso/CMP---Conexao-multi-plataformas) | Validar filas, idempotência, consentimento e confirmação de publicação; usar ambiente de teste. | Aguardando execução |
| 43 | [RIP---replica-imagem-programas](https://github.com/douglascorreacavasso/RIP---replica-imagem-programas) | Reconciliar identidade RIP/HIP e verificar existência de código; não reconstruir ou fundir sem evidência. | Aguardando execução |
| 44 | [VA---Vendedor-Assistente](https://github.com/douglascorreacavasso/VA---Vendedor-Assistente) | Testar catálogo, estoque, preço, links de loja e leitura pelo Marketron. | Aguardando execução |
| 45 | [MCRF---padr-es-de-dados-menores](https://github.com/douglascorreacavasso/MCRF---padr-es-de-dados-menores) | Validar padrões finos SUTIL, controles negativos e generalização. | Aguardando execução |
| 46 | [VID-A-criar-v-deos](https://github.com/douglascorreacavasso/VID-A-criar-v-deos) | Testar composição, timeline, mídia autorizada e exportação audiovisual. | Aguardando execução |
| 47 | [PLAYER---criar-jogos](https://github.com/douglascorreacavasso/PLAYER---criar-jogos) | Testar rig/poses/timeline, NPC com navegação e skinning de malhas importadas; preservar editor. | Aguardando execução |
| 48 | [New-API](https://github.com/douglascorreacavasso/New-API) | Validar contratos API, autenticação, esquema, erros e compatibilidade de versão. | Aguardando execução |
| 49 | [Marketron](https://github.com/douglascorreacavasso/Marketron) | Testar catálogo VA, timeline sonora, recorte não destrutivo e exportação PCM; CMP só com autorização. | Aguardando execução |
| 50 | [CAIN_Lab](https://github.com/douglascorreacavasso/CAIN_Lab) | Testar bancada causal e transferência em sementes inéditas; não confundir com Autotelic. | Aguardando execução |
| 51 | [GRAVA-TELA](https://github.com/douglascorreacavasso/GRAVA-TELA) | Testar recuperação de vídeo/PCM, sincronização e espaço insuficiente; somente captura autorizada. | Aguardando execução |
| 52 | [Studio-Games](https://github.com/douglascorreacavasso/Studio-Games) | Testar múltiplos níveis, portais, regras, animações e exportação sem perda. | Aguardando execução |
| 53 | [PREG-O](https://github.com/douglascorreacavasso/PREG-O) | Testar OCR tabular, rastreabilidade e simulação temporal; sem negociação real. | Aguardando execução |
| 54 | [Arquiteto-Infinity](https://github.com/douglascorreacavasso/-Arquiteto-Infinity) | Reproduzir erro do ciclo 9 e exportação de relatório/pacote; testar falhas de provedor e persistência. | Aguardando execução |
| 55 | [CAIN---Autotelic](https://github.com/douglascorreacavasso/CAIN---Autotelic) | Validar colisões, capacidade, metas e aprendizagem contra controle aleatório, sessões separadas. | Aguardando execução |
| 56 | [VOTRA — Visão Óptica Tridimensional em Robôs e Ambientes](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes) | Validar temporalidade da captura, calibração e profundidade métrica/relativa; preservar privacidade e abstenção. | Código publicado: base temporal; CI aprovada |

## Registros
Os estados iniciais significam que as tarefas estão registradas, não despachadas para chats. Atualizações reais devem ser comprovadas por links de commit e resultado.

- Nº 56: [commit de integração da base temporal](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/ce72c2ec7306fdfdd6b7b5e355533f717d8f5e87). Demais itens ainda não executados nesta rodada.
