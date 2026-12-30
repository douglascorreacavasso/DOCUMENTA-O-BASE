# História e decisões da tríade

## 0.1.0-draft.1 — 28/12/2026

- Proposta de Douglas: separar proatividade, interpretação e execução adaptativa.
- ADR-001: 3 repositórios e serviços independentes; não fundir memórias nem pesos.
- ADR-002: linguagem intermediária tipada; políticas de autorização são independentes de LLM.
- ADR-003: recibos, checkpoints e idempotência como condição de continuidade; estados terminais distinguem conclusão, falha e bloqueio.
- ADR-004: reaproveitar funções comprovadas do portfólio; nenhuma integração externa declarada homologada.
- ADR-005: Python 3.11+ / SQLite para baseline local, HTTP loopback autenticado opcional; interfaces desktop propostas, não implementadas. Escolhas sujeitas a ensaio.
- ADR-006: não movimentar a branch principal do portfólio antes de revisão; publicar candidato documental separado; os três repositórios públicos foram criados pelo autor e localizados na conta principal; manter nomes reais.
- Verificação D0 local: 3 schemas, 3 fixtures, 7 negativos de formato, 3 hashes e correlação de IDs por projeto passaram; cópias iguais; testes de runtime ainda inexistentes.

## Registro obrigatório de evolução
Para cada rodada: data, versão base/commit, objetivo e escopo, mudanças, motivo, autor, provas reais, negativos, regressões, bloqueios, versão candidata, decisão de promoção e rollback. Atualizar README, arquitetura, fluxos, contrato e plano quando afetados. Não declarar homologado a partir de desenho, arquivo ou teste sintético.


## 0.1.0-d1.candidate.1 — 28/12/2026

- ADR-006: corte vertical inicial de critérios de leitura, gramática fechada e adaptador POSIX; nenhuma autorização derivada de texto.
- ADR-007: bases SQLite independentes e recibos vinculados ao escopo, idempotência e hash de evidência; retomada explicitamente autorizada.
- 24 testes funcionais aprovados localmente. PRs em rascunho e evidência em CHECKPOINT.md. Nenhuma homologação externa.

## 0.1.0-d2.candidate.1 — 28/12/2026

- ADR-008: DAG explícito imutável, prioridade local, lease SQLite e journal pré-despacho; estados de incerteza sem falso sucesso.
- ADR-009: consulta de recibos históricos e replay limitado do mesmo comando read-only, sem repetir depois de confirmação.
- ADR-010: catálogo é interseção de autorização e capacidade disponível; não concede privilégio. 52 testes unitários/integrados aprovados no laboratório Linux.

## 0.1.0-d3.candidate.1 — 28/12/2026

- ADR-011: expansão delimitada por recibo real e orçamento; meta composta busca digest sem falso sucesso quando alternativas não coincidem.
- ADR-012: proposta de ordenação não tem autoridade; somente permutação validada, fallback determinístico. Separação de experiências preservada.
- ADR-013: catálogo POSIX com nova capacidade de contagem literal; sonda não equivale a suporte Windows. 79 testes finais aprovados em Linux.

## 0.1.0-d4.candidate.1 — 28/12/2026

- ADR-014: comunicação por processos locais fixos e envelope versionado; configuração local independente, sem shell ou transporte remoto.
- ADR-015: experiência separada por receptor, projeto, escopo e digest; feedback somente de observações revalidadas, deduplicação por missão/tarefa, ranking prioriza e nunca prova estado presente.
- ADR-016: propostas D4 correlacionadas não concedem autorização nem ampliam candidatos. 107 testes funcionais locais aprovados.

## 0.1.0-d5.candidate.1 — 28/12/2026

- ADR-017: meta textual verificável com literal, mínimo de ocorrências, candidatos derivados da listagem e isolamento da experiência por objetivo.
- ADR-018: aprendizado explícito de alias exato no EXEGESE, confirmação local e recibo de sucesso, sem alterar gramática reconhecida; revalidação de catálogo e política em cada uso.
- ADR-019: observações do Executor deduplicadas por recibo e capacidade solicitada; ranking descritivo, sem remapeamento nem concessão de autoridade.
- ADR-020: documento Word obrigatório com desenhos de componentes e fluxogramas incorporados a cada revisão da arquitetura; fontes Markdown/Mermaid preservados.
- 123 testes locais aprovados, incluindo 16 novos; três regressões D0 aprovadas. Candidatos, sem merge ou homologação Windows/BIM/CAIN.

## 0.1.0-d6.candidate.1 — 28/12/2026

- ADR-021: busca em ondas persistidas, próximo lote somente após lote terminal sem alvo, limite de orçamento e sem duplicação de tarefa.
- ADR-022: prévia de sequência explícita EXEGESE, sem persistência de interpretação ou despacho; cada cláusula passa por catálogo/política.
- ADR-023: quinta capacidade POSIX read_only, contagem LF em UTF-8 e verificação por duas observações, política independente do Executor.
- ADR-024: adapter CAIN opt-in somente loopback, instância configurada, resposta validada como permutação; double HTTP, sem modelo real. Aprendizado anterior tem prioridade.
- 140 testes aprovados, três regressões D0. Word com desenhos e fontes DOT por candidato; sem homologação externa, sem merge.

## 0.1.0-d7.candidate.1 — 28/12/2026

- ADR-025: portfólio local durável de missões explicitamente autorizadas, round-robin e quantum; limites separados, serviço indisponível adiado no ciclo de ativação, retomada aprovada.
- ADR-026: prévia de DAG explícito no EXEGESE, validação de ciclos e dependências; gate ÍMPETO exige aprovação e correspondência integral aos critérios, sem inferir autorização.
- ADR-027: replanejar apenas cauda do pool de ondas, permutação verificada, hash de decisão e cursor persistidos; estratégia por missão opcional na carteira.
- ADR-028: sexta capacidade POSIX read_only, contagem de palavras por whitespace Unicode, recibo com evidência. Plano Windows sem adaptador funcional.
- 161 testes locais aprovados, três regressões D0; Word e fontes DOT atualizados; sem homologação externa ou merge.

## 0.1.0-d8.candidate.1 — 28/12/2026

- ADR-029: teto durável de passos reservados por carteira, serviço virtual ponderado, persistência antes do despacho e sem reembolso; reserva pendente impede novas admissões até recuperação explícita.
- ADR-030: objetivo estático conhecido convertido em proposta DAG canônica, list_first opcional; texto livre não dá autoridade, prévia não despacha e gate continua obrigatório.
- ADR-031: métrica agregada de texto read_only por duas observações; núcleo puro portátil, preflight Windows sintático sem I/O nem capacidade habilitada.
- ADR-032: fábrica de replanners por missão, experiência somente verificada; captura final explicitamente invocada.
- 181 testes locais aprovados, 20 novos, três regressões D0, Word e fontes DOT em todos os repositórios. Candidatos em rascunho, sem homologação externa.

## 0.1.0-d9.candidate.1 — 28/12/2026

- ADR-033: folga estimada de prazo relativo e tarefas restantes, política opcional imutável sobre orçamento D8; empate ponderado e cursor.
- ADR-034: intenção de cancelamento durável, propagação e reconciliação cooperativa; recibos confirmados preservados, ausência de confirmação permanece uncertain, sem reembolso ou kill.
- ADR-035: diagnóstico estático de slots correlacionado, sem comando, mutação ou autoridade; prévia D8 e gate separados.
- ADR-036: sonda Windows candidata relativa a handle de raiz confiável, separada de catálogo e RPC; double não comprova funcionamento nativo. Gate explícito e ensaio opt-in.
- 201 testes locais aprovados, 20 novos, três regressões D0. Word D9 e fontes DOT em todos os repositórios; sem merge ou homologação externa.

## 0.1.0-d10.candidate.1 — 28/12/2026

- ADR-037: ativação identificada e cota de ticks persistente, consumo atômico com reserva D8; retomada e fechamento explícitos, sem reembolso ou daemon.
- ADR-038: duração descritiva por escopo/capacidade a partir de recibos revalidados, deduplicação, p75 empírico e fallback; somente prioridade, sem autoridade ou garantia.
- ADR-039: critérios SHA esperado e tamanho máximo, alternativas de listagem e seed escolhido explicitamente, sem inferência de autoridade.
- ADR-040: autorização estática opt-in do Executor por ID e inputs, binding de perfil, verificador do critério independente; sonda Windows por missão isolada sem recibo/catálogo.
- 222 testes locais aprovados, 21 novos, três regressões D0, três documentos Word com seis desenhos; sem merge ou homologação externa.

## 0.1.0-d11.candidate.1 — 28/12/2026

- ADR-041: broker local pré-autorizado, regras imutáveis e deduplicação, cota e namespace reservado; claim persistente e reutilização D8–D10 sem reembolso.
- ADR-042: referências literais sobre evidência de listagem validada, escopo e recibo vinculados, ambiguidade explícita; não implica autorização.
- ADR-043: laboratório POSIX de escrita mínima isolada, identidade/hash, journal prepared/created/rollback_pending/rolled_back, interrupções incertas sem reconciliação automática.
- ADR-044: medidas descritivas de fila/duração e ensaio pareado mínimo; não afirmar generalização, homologação ou suporte Windows.
- 246 testes aprovados, 24 novos, três verificações D0; Word D11 com seis desenhos, fontes DOT, versões anteriores preservadas.

## 0.1.0-d12.candidate.1 — 28/12/2026

- ADR-045: ciclo de vida de serviço local opt-in, thread/host confiável, cota de polls e proprietário persistentes; pausa/parada e recuperação confirmada sem devolver orçamento.
- ADR-046: revalidar nomes com prova de duas missões distintas no mesmo escopo, escolha literal explicitada, autoridade falsa e recomputação pelo ÍMPETO.
- ADR-047: registrar identidade após criação exclusiva antes dos bytes; reconciliar somente identidade/hash comprovados ou ausência observada, sob confirmação de parada; nunca adotar incógnita.
- ADR-048: bancada Windows opt-in de duas sondas fixas isoladas; recusa em Linux, sem homologação ou rota de escrita.
- 269 testes aprovados, 23 novos, três verificações D0; Word D12 com seis desenhos, DOT e Mermaid, versões anteriores preservadas.

## 0.1.0-d13.candidate.1 — 28/12/2026

- ADR-049: painel local CLI/JSON, revisão de geração para controles CAS, stop cooperativo, recover confirmado e auditoria; recuperação D8 separada.
- ADR-050: comparar fingerprints de conteúdo por provas SHA-256 independentes e mesmo escopo, sem inferir identidade física ou autorização.
- ADR-051: rollback em grupo com prévia hash/ordem/escopo, revalidação por item, parada em erro e resultado parcial, não atômico.
- ADR-052: ensaios de interrupção real de subprocesso em laboratório temporário para serviço, escrita e rollback; não equiparar a falha elétrica ou homologação.
- 289 testes aprovados, 20 novos, três verificações D0, Word D13 com seis desenhos, DOT/Mermaid e versões anteriores preservadas.

## D14-design.1 — 28/12/2026 (somente documentação)

- ADR-053: congelar a expansão funcional; separar revisão documental e runtime D13. Formalizar especialidades, decisões, prova e lacunas lógicas antes de adicionar capacidades.
- ADR-054: consolidar interface em três áreas por programa com painel lateral; 12 maquetes estáticas e 12 diagramas embutidos em três documentos Word (16 páginas cada), com fontes individuais; não declarar implementação de GUI.
- ADR-055: EXEGESE compila contratos; ÍMPETO decide missão; Executor aplica política e adapta execução. CAIN/modelo local é fonte de propostas, sem autoridade. Preservar bancos e escopo.
- Regressão D13: 289/289 + três D0; nenhuma alteração no runtime ou VERSION; sem merge.

## 0.1.0-d15.candidate.1 — 28/12/2026

- ADR-056: separar observação verificada e objetivo atingido; preservar evidência negativa válida e distinguir busca esgotada de incompleta.
- ADR-057: ensinar alias só a partir de comando recompilado e prova semântica válida; dependências são lista/tupla explícita de IDs, catálogo copiado único.
- ADR-058: revalidar recibos novos e persistidos, dependências e semântica da prova; recusar divergência sem repetir ação. Hash não autentica origem; predecessor histórico sem inputs completos tem validação limitada.
- 311 testes locais aprovados, 22 novos; três verificações D0. Três Word de três páginas com diagrama e fonte DOT/Mermaid. Sem extensão de capacidade, schema ou tela; D14 preservado; main intocada.

## 0.1.0-d16.candidate.1 — 28/12/2026

- ADR-059: critérios estáticos são conjuntivos; validar contradições necessárias por caminho, sem fundir IDs, sem solver geral e sem inferir autoridade. Validador puro compartilhado; preview/diagnóstico EXEGESE, plan ÍMPETO e StaticGrants opt-in Executor.
- ADR-060: quantum limita passos de tarefa; reduzir bloqueios transitivos e decidir a descoberta mesmo na fronteira do quantum. Encerrar por prova existente antes do stop; não despachar ou materializar novas ondas depois do prazo/cancelamento.
- ADR-061: fase da descoberta ainda não reduzida permanece paused, retomada requer autorização e não repete observação; lista vazia comprovada depois do prazo não basta para esgotamento timely. Sem migração histórica ou mudança de carteira.
- 331 testes aprovados, 20 novos, três verificações D0. Sete páginas Word com quatro desenhos e fontes; D14/D15 preservados; main intocada.

## 0.1.0-d17.candidate.1 — 28/12/2026

- ADR-062: tradução indisponível conserva pending sem consumir tentativa de execução. Lookup indisponível conserva dispatching sem autorizar replay; ausência confirmada e falha de consulta são resultados distintos. Recusa do replay ou ausência de comando persistido não provam que tentativa anterior não teve efeito.
- ADR-063: carteira defere missão até nova invocação autorizada; preserva reserva D8 consumida e avança para missões independentes. Não altera orçamento, política ou contrato.
- ADR-064: acesso a recurso do SO indisponível não equivale a recusa explícita. Cliente preserva diagnósticos D16 coerentes; valida dependências e correlação. Quatro schemas e módulos compartilhados preservados.
- 353 testes aprovados, 22 novos (17 falharam inicialmente na D16), três verificações D0. Sete páginas Word com quatro desenhos e fontes. Sem migração, nova tela, homologação Windows/BIM/CAIN ou merge.

## 0.1.0-d18.candidate.1 — 28/12/2026 (publicado em 29/12)

- ADR-065: reduzir prova durável antes de cancelamento ocioso da carteira, com mesmo redutor do loop; fases terminais preservadas, sem materializar novas ondas.
- ADR-066: snapshot SQLite por relatório de missão; deferimento histórico não é espera de missão terminal. Preservar reservas, sem snapshot global.
- ADR-067: ensino confirmado verifica instrução vencedora na mesma transação; lookup não confunde chave divergente com ausência da tarefa, recusa múltiplas provas válidas de predecessor.
- 369 testes aprovados, 16 novos (11 falharam primeiro na D17), três D0, sete páginas Word e quatro diagramas. Sem capacidade nova, migração, homologação ou merge.

## 0.1.0-d19.candidate.1 — 29/12/2026

- ADR-068: prova comum verifica ordem dos instantes com fuso e fração decimal integral; no perfil sem evidência, nenhum hash/check ou efeito verificado. Não autentica relógio nem modifica prazo local.
- ADR-069: ÍMPETO valida prova no IPC/decisão; EXEGESE reaproveita verificador comum para ensino, referência e fingerprint. Recibo incoerente não libera dependência, aprendizado ou referência.
- ADR-070: Executor não persiste cronologia invertida, não reexecuta para reparar prova e não usa incerteza/observação inválida como amostra de telemetria.
- 384 testes aprovados, 15 novos (12 falharam na D18), três D0, seis páginas Word e três desenhos; prova comum versionada. Sem migração, nova capacidade, homologação ou merge.


## 0.1.0-d20.candidate.1 — 29/12/2026

- ADR-071: conferir prévia estática pelo plano e command_matches locais antes de apresentá-la; preservar gate explícito de aprovação.
- ADR-072: nos workers, ValidationError retorna invalid, sem dados; não mascarar argumento inválido como falha de transporte.
- ADR-073: predecessor strict_static exige capacidade, inputs e critério da concessão local; hash não autentica o banco. Perfil legado sem ampliação.
- 397 testes (13 novos; dez falhavam na D19), três verificações D0, nove tarefas reais no IPC com retomada 3+6, serviço local por relógio, seis páginas Word e três diagramas. Windows/BIM/CAIN e GUI pendentes; sem merge.


## 0.1.0-d21.candidate.1 — 29/12/2026

- ADR-074: aproveitar núcleo de execução validado com adaptador Windows read-only candidato ativado em configuração local explícita; raiz NTFS fixa por identificador e vínculo de recibo distinto; preservar POSIX e schemas.
- ADR-075: interpretação usa somente catálogo e concessão existentes; ÍMPETO conserva missão recuperável se worker escolhido estiver indisponível; nenhuma migração automática de ambiente.
- ADR-076: separar testes locais/doubles de ensaio Windows nativo, e ensaio nativo de homologação de produção. CI isolada publicada; ensaio nativo aprovado após dois ajustes exclusivos na bancada.
- 412 testes locais aprovados, 15 novos, três verificações D0, seis páginas Word e três diagramas. Sem expansão de capacidades, instalação, migração ou merge.


**Resultado nativo confirmado:** [CI 52572130049](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52572130049), Windows real, Python 3.12, commit `a85e14c82a462f5e814e0ca5f634722b221cd4f3`. Log: executed=true, criteria=8, capabilities=6, receipts=8, hardlink_refused=true, replay_unchanged=true, root_mismatch_denied=true, homologated=false. [Primeiro ensaio](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52571641639) recusou caminho final divergente da pasta temporária; [segundo](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52571930105) falhou na limpeza por conexão SQLite aberta. Corrigidos somente os preparativos (resolução do caminho físico) e encerramento da bancada (fechamento explícito SQLite); regras do Executor intocadas. 128/128 testes locais do Executor reexecutados com sucesso. Três documentos Word atualizados e novamente renderizados, seis páginas. O commit documental posterior não alterou código testado.


## 0.1.0-d22.candidate.1 — 29/12/2026

- ADR-077: bancada compartilhada com três processos reais e pares fixados por commit, plataforma escolhida explicitamente; executar oito critérios estáticos, sem expansão de núcleo ou contratos.
- ADR-078: queda do coordenador após commit real do Executor; recuperar reserva somente após parada confirmada e expiração real do lease, sem reembolso. Lookup indisponível preserva despacho e tentativa; consulta válida não reexecuta.
- ADR-079: oito provas e histórico de três registros anteriores preservados em Linux/POSIX e Windows real, 10 reservas em ambos. Separar resultado de laboratório e homologação de produção. [CI 52577969251](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52577969251).
- 416 testes locais aprovados, quatro novos, três verificações D0, seis páginas Word e três diagramas. Sem alteração de núcleo, schemas, maquetes, migração, instalação ou merge.


## 0.1.0-d23.candidate.1 — 29/12/2026

- ADR-080: verificar a regra habilitada e evento running dentro da transação de cada reserva; revogar bloqueia novas admissões, preserva quantum já admitido e orçamento.
- ADR-081: reconciliar sessões de eventos apenas quando não houver reserva inflight nem owner; missão terminal, orçamento esgotado ou regra revogada fecham metadados correspondentes, sem modificar recibos ou tarefas. Serviço observa e resolve terminal sem poll adicional.
- ADR-082: executar quatro cenários com trabalhadores reais em POSIX e Windows; 17 critérios, 15 recibos/traduções/reservas, duas tarefas canceladas sem reexecução. [CI D23](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52585636131); [regressão D22](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52585635905).
- 423 testes locais aprovados, sete novos (quatro reproduzem falhas D22), três verificações D0, seis páginas Word, três diagramas. Somente núcleo ÍMPETO alterado; schemas e pares preservados. D24: ligar controles/estado existentes às maquetes; sem homologação, instalação, migração ou merge.


## 0.1.0-d24.candidate.1 — 29/12/2026

- ADR-083: separar interface e modelo de apresentação de cada motor; três aplicativos Tk/ttk, nove abas, fila de trabalho fora do thread gráfico. Sem novo serviço de rede nem autoridade por widget.
- ADR-084: ÍMPETO lê bancos existentes em modo somente leitura, com relatórios do domínio; pause usa confirmação e CAS do ServicePanel. EXEGESE gera prévias sem persistência e restringe histórico por digest/escopo; limpar resultado obsoleto.
- ADR-085: Executor admite modo read_only opt-in na abertura do adaptador base/Windows, valida binding e proíbe execute; usar lookup do núcleo para verificar recibos. Perfil padrão e schemas preservados.
- 435 testes locais aprovados, 12 novos, três verificações D0; bancada POSIX de modelos e [Windows com nove abas](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596980031) aprovadas, três critérios/recibos, sem reexecução. [D23](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596979792) e [D22](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596979886) regressões aprovadas. Seis páginas Word e seis diagramas; não são screenshots de UI. D25: ensaio de host BIM/Gerente, sem novas capacidades. Sem homologação, instalação ou merge.

## 0.1.0-d25.candidate.1 — 29/12/2026

- ADR-086: integrar ficha do Gerente real por adaptador fino; registro de missão explícito e aprovação da revisão, não interpretar texto como autorização; manter fila do Triângulo separada.
- ADR-087: reutilizar broker, orçamento, serviço, EXEGESE e Executor; somente leitura e quota de um evento, sem duplicar estado ou autoridade.
- ADR-088: ensaio fixado por commit e blob, modelo e dependências isolados; regressão 442/442 local, Windows D25/D22 aprovadas; D23 falhou uma vez em revogação, passou na repetição, causa não determinada. Candidato não homologado; D26 conecta host real.

## 0.1.0-d26.candidate.1 — 29/12/2026

**Confirmação real do Gerente ligada ao ÍMPETO.** [BIM PR 3](https://github.com/douglascorreacavasso/BIM---o-Jarvis/pull/3) candidato opt-in, com `GerenteHost` provisionado pelo host confiável e missão única pré-aprovada somente leitura. `impeto iniciar` apresenta revisão, `confirmo impeto` consome confirmação específica atomicamente (mínimo 2 s, TTL 180 s), `impeto status` observa estado. Confirmação genérica, ambígua, imediata, cancelada ou expirada não admite evento. O broker D25 e serviço D12 preservam uma ativação, orçamento, journals e recuperação explícita; fila do Triângulo e nove abas D24 intactas. EXEGESE e Executor mantêm seus motores e contratos.

- ADR-089: sessão explícita provisionada; vincular revisão de missão, regra, carteiras, journals e configuração; nenhuma autoridade derivada de texto ou modelo.
- ADR-090: confirmação específica, consumo atômico e início condicionado ao serviço configurado; não duplicar evento, nem retomar automaticamente serviço pausado/falho.
- ADR-091: código real do Gerente, classificador e fala por texto; 448/448 testes locais (211 ÍMPETO, 105 EXEGESE, 132 Executor), POSIX e [Windows D26](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52623848815) aprovados (job 162844868886). Três traduções, três recibos e três reservas; pausa e retomada sem reexecução. Cinco repetições POSIX e cinco Windows de revogação D23 aprovaram; a causa da falha intermitente anterior não foi isolada. Regressões [D22](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52623848465), [D23](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52623848427), [D25](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52623848430) aprovadas.
- Código testado: ÍMPETO `81e457b33e16555cd6af5d4b15b69847784cf64b`, EXEGESE `5d1489bfecd0cce462cc25662de971194d08bbee`, Executor `2dd3ddf7a239d3dab62a7f2ad6c416fa671e4fbd`, BIM `cd13ac2ff1d264542b6c9f92df2fb2ae3e70a26b`.
- Word: seis páginas e seis diagramas renderizados e conferidos: [ÍMPETO Word](https://github.com/douglascorreacavasso/-MPETO/blob/906075fc53b2cae801d4887cabcbe023398e084f/documentos/ARQUITETURA-D26.docx) · [EXEGESE Word](https://github.com/douglascorreacavasso/EXEGESE/blob/0363a2aa0741ff863a2ef3d8fb3c1b16cb58b0de/documentos/ARQUITETURA-D26.docx) · [Executor Universal Word](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/a3692370192fcf86b0f421dc446fa1cacf390dee/documentos/ARQUITETURA-D26.docx). [POSIX](https://github.com/douglascorreacavasso/-MPETO/blob/906075fc53b2cae801d4887cabcbe023398e084f/documentos/evidencias/D26-posix.json) · [Windows](https://github.com/douglascorreacavasso/-MPETO/blob/906075fc53b2cae801d4887cabcbe023398e084f/documentos/evidencias/D26-windows.json).

**Próximo gate D27:** CAIN como proponente criativo controlado, não executor ou autorizador; validar bootstrap real do host e configuração local. Microfone, autenticação de voz, UI no desktop instalado, macOS e homologação permanecem pendentes. Sem instalação, migração ou merge.

## D27 — CAIN como proponente criativo controlado (29/12/2026)

**Estado:** candidato 0.1.0-d27.candidate.1. Integração do fornecedor CAIN existente ao serviço contínuo do ÍMPETO; EXEGESE e Executor preservam o código e o contrato existentes. CAIN v0.6.12, commit `98346ff39b085ac3a330559a832c376478271951`, permanece inalterado. O CAIN não autoriza nem executa comandos.

- ADR-092: perfil CAIN opt-in, endpoint HTTP loopback explícito e identidade de instância; perfil imutável na revisão D26 confirmada. Sem envio de instruções do usuário, caminhos absolutos, conteúdo de arquivos ou credenciais.
- ADR-093: somente reordenar a cauda elegível de duas ou mais alternativas de `files.locate_lines` após onda sem alvo. Aceitar apenas permutação exata correlacionada; ausência, erro, resposta inválida, CAIN ocupado ou identidade divergente preservam a fila anterior. Revalidar prazo, lease, cancelamento, orçamento e dependências antes de materializar cada tarefa. Prova do Executor decide conclusão, não o CAIN.
- ADR-094: espera limitada SQLite e repetição exclusiva da consulta de estado em BUSY/LOCKED; sem repetir autorização ou sinal, sem alterar a transação de reserva. Diagnóstico adicional no laboratório Windows D23.

**Código:** [D27](https://github.com/douglascorreacavasso/-MPETO/commit/a2a6095c1b2bda136a4e82ecc745ef0219469e14), [correção de leitura](https://github.com/douglascorreacavasso/-MPETO/commit/f188fe603b1feb3c6564695122187560b626fb37), [contenção SQLite](https://github.com/douglascorreacavasso/-MPETO/commit/d8bdbe09bc0b23b3daebd35f0d58e588f8993804).

**Evidência:** 456/456 testes locais (219 ÍMPETO, 105 EXEGESE, 132 Executor); 14 focais aprovados em três repetições. [CI D27](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52641888118): servidor HTTP real CAIN com Ollama simulado; Linux ponta a ponta em cinco cenários, 19 traduções/recibos/reservas (3 passos na proposta válida; 4 nos demais); Windows valida somente transporte HTTP. [D23 anterior](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52641887984) falhou em signal_pause_resume, causa específica não isolada. Regressões finais Windows [D22](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52646992355), [D23](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52646992293) e [D26](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52646992302) aprovadas; D26 repetiu revogação cinco vezes.

**Documentos Word com diagramas:** [ÍMPETO Word](https://github.com/douglascorreacavasso/-MPETO/blob/f9280b5af26450f519c609f99c21edcd8af2751f/documentos/ARQUITETURA-D27.docx) · [EXEGESE Word](https://github.com/douglascorreacavasso/EXEGESE/blob/85a42119e7726d812fea6f715109df05084db920/documentos/ARQUITETURA-D27.docx) · [Executor Universal Word](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/9454ce6a59f6296c5d7202586d5c15eddfd7f32f/documentos/ARQUITETURA-D27.docx). [Evidências D27](https://github.com/douglascorreacavasso/-MPETO/tree/f9280b5af26450f519c609f99c21edcd8af2751f/documentos/evidencias).

**Próximo gate D28:** listagem dinâmica e dependências no adaptador Windows nativo com identidade de raiz, vínculo de escopo, recibos e recusa segura; não simular capacidade indisponível. Depois: bootstrap real BIM, provisionamento CAIN e modelo Ollama real. Windows dinâmico, macOS e homologação continuam pendentes. Sem instalação, migração ou merge; main preservada.

## D28 — Busca dinâmica Windows NTFS (29/12/2026)

**Estado:** candidato 0.1.0-d28.candidate.1. O Executor Universal agora possui perfil nativo D28 explícito e limitado a busca por linhas, literal e SHA-256. ÍMPETO e EXEGESE preservam lógica e schemas. CAIN e BIM permanecem inalterados; a bancada inicia GerenteHost, serviço contínuo, workers e HTTP CAIN real com Ollama simulado.

- ADR-095: manter D21 estático; selecionar D28 exclusivamente mediante configuração local `windows_candidate.profile = "dynamic-d28"`, `approved = true`, identidade NTFS de raiz explicitamente concedida. Banco vinculado a missão, identidade, criação e perfil; sem promoção por RPC ou fallback.
- ADR-096: enumeração relativa ao handle aberto, GetFileInformationByHandleEx (classes 11 e 10), duas observações equivalentes, limite total de 50 entradas, filtro de nomes, casefold, diretórios, reparse points, offline, tamanho e hardlinks; recusar mudança de identidade/metadados e excesso. Não afirmar snapshot atômico nem identidade de arquivo fixa entre passos.
- ADR-097: prova durável task-001, nome exato dentro do resultado, candidato limitado por missão/orçamento; duas leituras verificadas e idempotência. Apenas leitura em NTFS local, sem recursão, escrita, shell ou outras capacidades indiscriminadas. CAIN não ganha autoridade.

**Código:** [Executor D28](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/0fbe170d9f2fbb1caa74537f67f2eae8294d8ae4); [bancada ÍMPETO D28](https://github.com/douglascorreacavasso/-MPETO/commit/74e793251ca602edef0d67dc782e6d7572f05ee7). EXEGESE continua no código existente e CAIN permanece `98346ff39b085ac3a330559a832c376478271951`.

**Evidência:** 469/469 testes locais (219 ÍMPETO, 105 EXEGESE, 145 Executor, 13 novos D28). [CI Executor Windows D28](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52648846054) aprovado: três buscas nativas NTFS, seis recibos, lookup/replay, dependências e nomes não listados recusados, symlink real e hardlinks excluídos, raiz divergente e limite de entradas recusados; D21 estático com oito recibos também aprovado. [CI D21](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52648845944) aprovado.

[CI tríade e CAIN em Windows](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52648998169) aprovado: cinco missões concluídas, 19 traduções/recibos/reservas, três etapas com proposta válida e quatro nos cenários inválido, ocupado, instância divergente e desligado; pausa/retomada sem nova ativação ou reexecução. Servidor HTTP real; Ollama simulado; arquivos e memória CAIN intactos. [Regressão D27](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52648997897) aprovada Linux e transporte Windows.

**Documentos Word:** [ÍMPETO Word](https://github.com/douglascorreacavasso/-MPETO/blob/0760bb6e72e8721d6603466fb85ddcbed709ebd7/documentos/ARQUITETURA-D28.docx) · [EXEGESE Word](https://github.com/douglascorreacavasso/EXEGESE/blob/db22548cb1d124191d5e4c174feed0df36417a8b/documentos/ARQUITETURA-D28.docx) · [Executor Universal Word](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/34aa0c3ab208afc69506f96478467e46c6148393/documentos/ARQUITETURA-D28.docx). [Evidência nativa direta](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/34aa0c3ab208afc69506f96478467e46c6148393/documentos/evidencias/D28-windows-native.json), [evidência integrada](https://github.com/douglascorreacavasso/-MPETO/blob/0760bb6e72e8721d6603466fb85ddcbed709ebd7/documentos/evidencias/D28-windows-integrado.json).

**Próximo gate D29:** validar provisionamento real do host BIM e CAIN com modelo Ollama real em ambiente autorizado. Sem instalar ou ativar automaticamente; macOS, capacidades gerais, homologação e execução no computador de Douglas não demonstrados. Sem migração ou merge; main preservada.
