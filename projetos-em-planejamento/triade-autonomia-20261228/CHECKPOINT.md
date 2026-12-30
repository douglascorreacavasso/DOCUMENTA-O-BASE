# Checkpoint documental D0 — 28/12/2026

Repositórios individuais localizados na conta douglascorreacavasso, atualização em main confirmada. Cada um contém 19 novos arquivos e preserva .gitattributes inicial. A árvore foi verificada, sem arquivos esperados ausentes; leitura da arquitetura coincide exatamente com o arquivo local. 

| Projeto | Commit fixado | Arquitetura | Plano de desenvolvimento | Evidência de formato |
|---|---|---|---|---|
| [-MPETO](https://github.com/douglascorreacavasso/-MPETO) | [c9d27d4d908a](https://github.com/douglascorreacavasso/-MPETO/commit/c9d27d4d908a72c32c9478a3ffd9c33633c06c08) | [Arquitetura](https://github.com/douglascorreacavasso/-MPETO/blob/c9d27d4d908a72c32c9478a3ffd9c33633c06c08/documentos/ARQUITETURA.md) | [Roadmap](https://github.com/douglascorreacavasso/-MPETO/blob/c9d27d4d908a72c32c9478a3ffd9c33633c06c08/documentos/PLANO-DE-DESENVOLVIMENTO.md) | [Verificação D0](https://github.com/douglascorreacavasso/-MPETO/blob/c9d27d4d908a72c32c9478a3ffd9c33633c06c08/documentos/VERIFICACAO-D0.md) |
| [EXEGESE](https://github.com/douglascorreacavasso/EXEGESE) | [7476e6c5e4f8](https://github.com/douglascorreacavasso/EXEGESE/commit/7476e6c5e4f844e2020c710495aa13c531e22bab) | [Arquitetura](https://github.com/douglascorreacavasso/EXEGESE/blob/7476e6c5e4f844e2020c710495aa13c531e22bab/documentos/ARQUITETURA.md) | [Roadmap](https://github.com/douglascorreacavasso/EXEGESE/blob/7476e6c5e4f844e2020c710495aa13c531e22bab/documentos/PLANO-DE-DESENVOLVIMENTO.md) | [Verificação D0](https://github.com/douglascorreacavasso/EXEGESE/blob/7476e6c5e4f844e2020c710495aa13c531e22bab/documentos/VERIFICACAO-D0.md) |
| [EXECUTOR-UNIVERSAL](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL) | [20e52dff45fb](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/20e52dff45fbaafe931d735436c6c9748a5d15a6) | [Arquitetura](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/20e52dff45fbaafe931d735436c6c9748a5d15a6/documentos/ARQUITETURA.md) | [Roadmap](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/20e52dff45fbaafe931d735436c6c9748a5d15a6/documentos/PLANO-DE-DESENVOLVIMENTO.md) | [Verificação D0](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/20e52dff45fbaafe931d735436c6c9748a5d15a6/documentos/VERIFICACAO-D0.md) |

Total: 57 novos arquivos nos três repositórios. D0 somente desenho e teste de contrato; não é código operacional ou instalação. 3 schemas + 3 fixtures + 7 negativos + 3 hashes por cópia, não 3 motores independentes homologados. Próximos candidatos: Executor R1 read-only Windows/Linux em sandbox, EXEGESE R1 compilador declarativo, ÍMPETO R1 missão persistente com simulação rotulada. A DOCUMENTAÇÃO BASE mantém o índice e os princípios da tríade, com cada repositório como fonte individual autoritativa.



## D1 — 0.1.0-d1.candidate.1 (28/12/2026)

Primeiro corte vertical da tríade: critério -> ÍMPETO -> EXEGESE -> Executor -> recibo/evidência -> conclusão. Uma ativação, três tarefas de leitura verificadas. Funções locais e três bancos SQLite independentes. Contratos 1.0.0 preservados. Linux x86_64, Python 3.12.16. Regressão D0 nos três repos e 24 testes unittest finais aprovados (4 EXEGESE, 5 Executor, 15 integração). 39 arquivos candidatos conferidos por SHA de blob; 13 arquivos de base preservados por repo, mains intactas.

| Projeto | Candidato | Commit | Evidência |
|---|---|---|---|
| -MPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [4dbc8e6af588](https://github.com/douglascorreacavasso/-MPETO/commit/4dbc8e6af5883def7227f111e9e3a2d3ece82c31) | [Prova D1](https://github.com/douglascorreacavasso/-MPETO/blob/4dbc8e6af5883def7227f111e9e3a2d3ece82c31/documentos/VERIFICACAO-D1.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [a90d8e27cba2](https://github.com/douglascorreacavasso/EXEGESE/commit/a90d8e27cba2d8001fab89cb98598427fcadee5e) | [Prova D1](https://github.com/douglascorreacavasso/EXEGESE/blob/a90d8e27cba2d8001fab89cb98598427fcadee5e/documentos/VERIFICACAO-D1.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [60d122473f8e](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/60d122473f8e9a2291c76b3acccfe4dd90aca4e6) | [Prova D1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/60d122473f8e9a2291c76b3acccfe4dd90aca4e6/documentos/VERIFICACAO-D1.md) |

Não homologado: DAG, leases, cancelamento, retries, mecanismos de criatividade ou aprendizado, CAIN/MÉTIS/BIM/Gerente, IPC autenticado, Windows/macOS e instalação física. Recibos são observações locais, não assinaturas criptográficas; nenhuma execução arbitrária ou externa. Próximo corte: fila com dependências e recuperação controlada, interpretação ampliada e adaptadores comprovados em ambientes autorizados.


## D2 — 0.1.0-d2.candidate.1 (28/12/2026)

DAG, dependências/prioridade persistidas, lease SQLite e token de confirmação, journal pré-despacho, consulta de recibos, tentativa limitada e cancelamento cooperativo em ÍMPETO. EXEGESE: catálogo e interseção de autorização/disponibilidade, gramática fechada ampliada. Executor: leitura de tamanho, dependências verificadas por recibo local, catálogo, lookup, associação única de tarefa/chave. Três bancos separados, nenhum schema 1.0.0 alterado.

52 testes unittest aprovados: 24 D1 preservados + 28 D2 (10 EXEGESE, 12 Executor, 30 integração); regressões contratuais D0 nos três OK. Dois encerramentos reais de subprocessos antes/depois do recibo; lease antecipado na fixture para simular 60s; retomada explícita e contagem de recibos verificada. 33 arquivos publicados e comparados por SHA; 18 blobs anteriores preservados por repo; main intacta.

| Projeto | Candidato | Commit | Evidência |
|---|---|---|---|
| -MPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [358831b2d85e](https://github.com/douglascorreacavasso/-MPETO/commit/358831b2d85e45a03e2a706b8f109d8aefa663f4) | [Prova D2](https://github.com/douglascorreacavasso/-MPETO/blob/358831b2d85e45a03e2a706b8f109d8aefa663f4/documentos/VERIFICACAO-D2.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [3badbbb177ab](https://github.com/douglascorreacavasso/EXEGESE/commit/3badbbb177ab6673aead3f02be2503e224af9c2f) | [Prova D2](https://github.com/douglascorreacavasso/EXEGESE/blob/3badbbb177ab6673aead3f02be2503e224af9c2f/documentos/VERIFICACAO-D2.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [86fd7673cf13](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/86fd7673cf13ec39e3ee3834d3294d13f61d01a7) | [Prova D2](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/86fd7673cf13ec39e3ee3834d3294d13f61d01a7/documentos/VERIFICACAO-D2.md) |

Limitações: somente laboratório Linux de leitura, callbacks locais confiáveis, lease local, deadline cooperativo; sem integração CAIN/MÉTIS/BIM/Gerente, modelos locais, Windows, CI, instalação física ou homologação. Próxima rodada: descoberta de tarefas/alternativas dentro do escopo; adaptador Windows somente com validação real; interfaces formais aos existentes sem fundir aprendizado.


## D3 — 0.1.0-d3.candidate.1 (28/12/2026)

Primeira descoberta dinâmica delimitada: ÍMPETO lista e cria candidatos por evidência, testa digests, descarta alternativas e conclui somente ao localizar conteúdo esperado; tarefa restante é dispensada. Porta local opcional para propostas de ordenação validada; rejeita nomes externos/duplicatas e mantém fallback determinístico. EXEGESE inclui aliases inequívocos, erro de clarificação e contagem literal em texto. Executor inclui quarta capacidade, comparação de contagem e hash, sonda de plataforma e validação independente do candidato contra recibo de listagem. Três bancos separados e schemas D0 preservados.

79 testes unittest aprovados (52 anteriores + 27 novos: 15 EXEGESE, 18 Executor, 46 integração), três regressões D0 aprovadas. 37 arquivos publicados e verificados por SHA; 21 blobs anteriores preservados por repo; main intacta. Fixture: alvo b.txt descoberto após a.txt incompatível, 3 recibos; callback controlado ordenando b.txt primeiro, 2 recibos. Não é resultado do CAIN real.

| Projeto | Candidato | Commit | Evidência |
|---|---|---|---|
| -MPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [e5b24ca86b07](https://github.com/douglascorreacavasso/-MPETO/commit/e5b24ca86b07458a40abb34e490cbff38bffb344) | [Prova D3](https://github.com/douglascorreacavasso/-MPETO/blob/e5b24ca86b07458a40abb34e490cbff38bffb344/documentos/VERIFICACAO-D3.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [cd8bd9b6b91b](https://github.com/douglascorreacavasso/EXEGESE/commit/cd8bd9b6b91bba10d2d19d3ef57b93653573934a) | [Prova D3](https://github.com/douglascorreacavasso/EXEGESE/blob/cd8bd9b6b91bba10d2d19d3ef57b93653573934a/documentos/VERIFICACAO-D3.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [82f35a79c818](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/82f35a79c8184abda80831b8a8951d3e673c6648) | [Prova D3](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/82f35a79c8184abda80831b8a8951d3e673c6648/documentos/VERIFICACAO-D3.md) |

Levantamento por commits fixados da API CAIN, BIM Gerente e MOTRIZ em [PORTFOLIO-D3.md](https://github.com/douglascorreacavasso/-MPETO/blob/e5b24ca86b07458a40abb34e490cbff38bffb344/documentos/PORTFOLIO-D3.md); sem modificar esses projetos. MÉTIS não localizado nominalmente. Porta de proposta testada em callback, não integração real. Linux somente leitura, sonda Windows com recusa simulada, sem modelo neural, CI, instalação física ou homologação. Próxima rodada: contrato versionado de propostas/feedback por receptor, ampliar metas verificáveis e ensaiar CAIN/BIM com conectores reais e ambiente autorizado.


## D4 — 0.1.0-d4.candidate.1 (28/12/2026)

Comunicação real entre processos locais: ÍMPETO inicia workers EXEGESE e Executor fixos via stdin/stdout JSON, envelope versionado, correlação por hash, configuração do Executor independente do pedido. Novo manifest D4 e schema wire idênticos; contratos D0 preservados. Banco de experiência do ÍMPETO separado de missão, interpretação e recibo. Feedback deduplicado e revalidado, particionado por receptor/projeto/escopo/digest; ranking empírico suavizado, sem modelo neural. Envelope de propostas opcional, não concede autorização.

107 testes unittest aprovados (79 anteriores + 28 novos: 22 EXEGESE, 25 Executor, 60 integração), três regressões D0 aprovadas. 44 arquivos candidatos conferidos por SHA; 27 blobs anteriores preservados ÍMPETO e 26 em cada outro repo; mains intactas. Demo real em fixtures: missão 1, 3 recibos, 2 feedbacks; missão 2, 2 recibos, 1 feedback, fonte experiência. Quando o alvo muda, novo teste comprovou outro candidato; sem falso sucesso. Comparação de uma fixture, não benchmark geral.

| Projeto | Candidato | Commit | Evidência |
|---|---|---|---|
| -MPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [f0f02104338f](https://github.com/douglascorreacavasso/-MPETO/commit/f0f02104338f9515fa59071380d3457983ab5f34) | [Prova D4](https://github.com/douglascorreacavasso/-MPETO/blob/f0f02104338f9515fa59071380d3457983ab5f34/documentos/VERIFICACAO-D4.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [abb7471ebea6](https://github.com/douglascorreacavasso/EXEGESE/commit/abb7471ebea60fa4c778e97c851d5f47a2433b05) | [Prova D4](https://github.com/douglascorreacavasso/EXEGESE/blob/abb7471ebea60fa4c778e97c851d5f47a2433b05/documentos/VERIFICACAO-D4.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [1e079e660472](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/1e079e6604726217373ffacf2ff189dbb0211bb5) | [Prova D4](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/1e079e6604726217373ffacf2ff189dbb0211bb5/documentos/VERIFICACAO-D4.md) |

[Demo reproduzível](https://github.com/douglascorreacavasso/-MPETO/blob/f0f02104338f9515fa59071380d3457983ab5f34/exemplos/demo-d4.py). Linux read-only, processos locais confiáveis, sem sandbox do SO ou autenticação remota, sem API real CAIN/BIM/MÉTIS/Gerente ou modelos neurais. Windows real, UI, instalação e homologação pendentes. Próxima rodada: conector real do portfólio com política explícita, ampliação de metas verificáveis e mecanismos de aprendizagem independentes; validação Windows em ambiente apropriado.

## D5 — 0.1.0-d5.candidate.1 — 28/12/2026

Busca textual dinâmica por literal e mínimo comprovado no ÍMPETO, aprendizado explícito de expressões exatas com revalidação no EXEGESE e telemetria operacional independente no Executor. O ranking aprendido não altera autorizações nem substitui evidência atual. Contratos D0 e transporte D4 preservados.

**123 testes locais aprovados** (107 anteriores + 16 novos: 28 EXEGESE, 30 Executor, 65 integração), três regressões D0 aprovadas. Piloto textual pareado executado em processos locais: 3 recibos na primeira missão, 2 na segunda, com experiência isolada por meta. Sem alvo, não conclui. 43 arquivos alterados conferidos por SHA, incluindo os três documentos Word binários; branches main intactas.

| Projeto | Candidato | Commit | Arquitetura (.docx) | Evidência |
|---|---|---|---|---|
| ÍMPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [70207fdf707a](https://github.com/douglascorreacavasso/-MPETO/commit/70207fdf707aed74ba307265436466d057b99958) | [Word com diagramas](https://github.com/douglascorreacavasso/-MPETO/blob/70207fdf707aed74ba307265436466d057b99958/documentos/ARQUITETURA-D5.docx) | [Prova D5](https://github.com/douglascorreacavasso/-MPETO/blob/70207fdf707aed74ba307265436466d057b99958/documentos/VERIFICACAO-D5.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [72c03e8b3361](https://github.com/douglascorreacavasso/EXEGESE/commit/72c03e8b3361ef53123f8621574064306be198c1) | [Word com diagramas](https://github.com/douglascorreacavasso/EXEGESE/blob/72c03e8b3361ef53123f8621574064306be198c1/documentos/ARQUITETURA-D5.docx) | [Prova D5](https://github.com/douglascorreacavasso/EXEGESE/blob/72c03e8b3361ef53123f8621574064306be198c1/documentos/VERIFICACAO-D5.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [e290de8e6800](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/e290de8e6800e95b9c942458b86c2ec7976cf78a) | [Word com diagramas](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/e290de8e6800e95b9c942458b86c2ec7976cf78a/documentos/ARQUITETURA-D5.docx) | [Prova D5](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/e290de8e6800e95b9c942458b86c2ec7976cf78a/documentos/VERIFICACAO-D5.md) |

Regra permanente: atualizar o documento de arquitetura **Word (.docx) com desenhos visuais** dos componentes e fluxogramas em cada revisão; manter os fontes técnicos Markdown/Mermaid. Os três Word D5 foram renderizados e conferidos, três páginas e duas figuras embutidas cada. Figuras não são formas editáveis no Word.

Limites: laboratório Linux, leitura sob política local; não houve instalação no PC físico, teste Windows, CI remoto ou integração real com CAIN/BIM. Próxima rodada: propostas/replanejamento verificáveis e conexão efetiva com portfólio mediante interface e autorização; plataformas adicionais requerem testes reais. PRs seguem em rascunho, sem merge.

## D6 — 0.1.0-d6.candidate.1 — 28/12/2026

ÍMPETO: replanejamento delimitado por ondas da meta files.locate_lines, pool e cursor persistidos, ativação após onda terminal sem alvo; conector CAIN local opt-in comunicando com /api/health e /api/chat, validando permutação/fallback. EXEGESE: prévia integral de sequência explícita de 2–8 cláusulas, cadeia de IDs, sem despacho nem alteração de DAG, e gramática para contagem de linhas. Executor: quinta capacidade read_only (linhas UTF-8, duas observações e recibo), política independente, adaptador POSIX 1.4.0.

**140 testes aprovados** (123 anteriores + 17 novos; 34 EXEGESE, 35 Executor, 71 integração); três regressões D0 de formato. Fixture em processos locais reais: onda 1, alvo no terceiro candidato, 4 recibos; segunda missão com experiência, 2 recibos. Retomada mantém 4 recibos únicos. CAIN testado com double HTTP local e API consultada no código do CAIN, não o modelo real. 47 arquivos atualizados e verificados por SHA, 110 blobs anteriores preservados, mains intactas. Três Word com 3 páginas e dois desenhos por documento, renderização conferida, fontes DOT versionadas.

| Projeto | Candidato | Commit | Arquitetura Word | Evidência |
|---|---|---|---|---|
| ÍMPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [939bc16a7ca4](https://github.com/douglascorreacavasso/-MPETO/commit/939bc16a7ca4173b96f5015ea073dda1e56bb883) | [Word com desenhos](https://github.com/douglascorreacavasso/-MPETO/blob/939bc16a7ca4173b96f5015ea073dda1e56bb883/documentos/ARQUITETURA-D6.docx) | [Prova D6](https://github.com/douglascorreacavasso/-MPETO/blob/939bc16a7ca4173b96f5015ea073dda1e56bb883/documentos/VERIFICACAO-D6.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [2688406f15e8](https://github.com/douglascorreacavasso/EXEGESE/commit/2688406f15e8efe3538289e0f93c33e3352ab1f9) | [Word com desenhos](https://github.com/douglascorreacavasso/EXEGESE/blob/2688406f15e8efe3538289e0f93c33e3352ab1f9/documentos/ARQUITETURA-D6.docx) | [Prova D6](https://github.com/douglascorreacavasso/EXEGESE/blob/2688406f15e8efe3538289e0f93c33e3352ab1f9/documentos/VERIFICACAO-D6.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [9a1708e4a1fa](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/9a1708e4a1fa3c2114b24a7fd2bcdd9ae2474e2c) | [Word com desenhos](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/9a1708e4a1fa3c2114b24a7fd2bcdd9ae2474e2c/documentos/ARQUITETURA-D6.docx) | [Prova D6](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/9a1708e4a1fa3c2114b24a7fd2bcdd9ae2474e2c/documentos/VERIFICACAO-D6.md) |

Limites: sem integração real BIM/CAIN/Ollama, Windows, CI remoto, instalação física ou promoção. Sem autonomia aberta, shell arbitrário ou escrita nos alvos; decisões circunscritas à missão autorizada. Próxima rodada: priorizar múltiplos objetivos, DAG a partir de prévias com gate de autorização, capacidades novas e homologação Windows/CAIN em ambiente aplicável.

## D7 — 0.1.0-d7.candidate.1 — 28/12/2026

ÍMPETO: carteira imutável de 1–16 missões autorizadas, cursor round-robin durável, quantum 1–8, retomada explícita e adiamento limitado de serviço temporariamente indisponível. Gate de DAG proposto com aprovação e correspondência integral aos critérios; replanejamento da cauda ainda não materializada, permutação e hash auditado, inclusive via carteira. EXEGESE: prévia declarativa de DAG de 1–16 passos, validação de IDs/dependências/ciclos, sem despacho. Executor: sexta capacidade read_only files.word_count (segmentos por whitespace Unicode, UTF-8 estrito, duas observações, recibo) e especificação do futuro adaptador Windows.

**161 testes aprovados** (140 anteriores + 21 novos; 40 EXEGESE, 41 Executor, 80 integração); três regressões D0 de formato. Dois projetos/missões em workers locais: 2 ticks, um recibo cada; após retomada, 6 ticks, três recibos por missão, sem duplicar. Serviço indisponível adiado; outro conclui. Replanejamento validado: 3 recibos vs 4 na ordem original, também 3 via carteira. Proposta inválida preserva fila. Fornecedor determinístico de envelope D7, double HTTP CAIN D6; não CAIN/Ollama real.

49 arquivos atualizados por SHA, 129 blobs anteriores preservados e mains intactas. Três Word de três páginas, seis desenhos e seis fontes DOT versionadas. Renderização conferida.

| Projeto | Candidato | Commit | Arquitetura Word | Evidência |
|---|---|---|---|---|
| ÍMPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [9fa6ed6bfdf9](https://github.com/douglascorreacavasso/-MPETO/commit/9fa6ed6bfdf9c37342b9dc82d142b6c2d736354e) | [Word com desenhos](https://github.com/douglascorreacavasso/-MPETO/blob/9fa6ed6bfdf9c37342b9dc82d142b6c2d736354e/documentos/ARQUITETURA-D7.docx) | [Prova D7](https://github.com/douglascorreacavasso/-MPETO/blob/9fa6ed6bfdf9c37342b9dc82d142b6c2d736354e/documentos/VERIFICACAO-D7.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [1d2dfd3c6a0f](https://github.com/douglascorreacavasso/EXEGESE/commit/1d2dfd3c6a0f26f52a689f312b05d94b1f2b7733) | [Word com desenhos](https://github.com/douglascorreacavasso/EXEGESE/blob/1d2dfd3c6a0f26f52a689f312b05d94b1f2b7733/documentos/ARQUITETURA-D7.docx) | [Prova D7](https://github.com/douglascorreacavasso/EXEGESE/blob/1d2dfd3c6a0f26f52a689f312b05d94b1f2b7733/documentos/VERIFICACAO-D7.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [0762231fb7f6](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/0762231fb7f68da6929b53f22d0accc90b1fb202) | [Word com desenhos](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/0762231fb7f68da6929b53f22d0accc90b1fb202/documentos/ARQUITETURA-D7.docx) | [Prova D7](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/0762231fb7f68da6929b53f22d0accc90b1fb202/documentos/VERIFICACAO-D7.md) |

Limites: execução sequencial, autorização e prazos por missão, sem orçamento agregado global; sem homologação Windows, BIM, CAIN/Ollama, CI remoto ou instalação física. [Plano Windows](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/0762231fb7f68da6929b53f22d0accc90b1fb202/documentos/ADAPTADOR-WINDOWS-D7.md) especifica gate, não implementação homologada. Sem merge. Próxima rodada: políticas de prioridade e orçamento global, decomposição de objetivos conhecidos, novos verificadores e laboratório Windows autorizado.

## D8 — 0.1.0-d8.candidate.1 — 28/12/2026

**ÍMPETO:** política opcional imutável de carteira, teto de 1–8192 passos reservados e pesos de 1–8 por missão. Escolha pelo menor serviço virtual, cursor e reserva persistidos antes do despacho; quantum limitado ao saldo, reserva única em curso e recuperação explícita se o processo anterior estiver encerrado e sem lease ativo. Não reembolsa passos reservados. Fábrica de replanejamento e feedback verificado por missão.

**EXEGESE:** compila de 1–16 critérios estáticos conhecidos em prévia DAG canônica; list_first opcional exige uma listagem já autorizada, não deduz autoridade de texto livre. Gate ÍMPETO continua exigindo correspondência com critérios e aprovação. **Executor:** sétima capacidade read_only files.text_stats (linhas, palavras, caracteres, bytes, SHA-256, UTF-8 estrito, duas observações), módulo portátil puro de métricas e preflight Windows de sintaxe/colisões, sem I/O.

**181 testes locais aprovados** (161 anteriores + 20 novos: 46 EXEGESE, 47 Executor, 88 integração), três regressões D0. Em carteira de peso 1/3 e teto 4, um e três recibos reais via workers locais; retomada não admite passos adicionais. Falha controlada antes do despacho deixou reserva pendente; concorrente recusado, recuperação sem reembolso, missão adiada sem falso sucesso. Prévia de objetivo validada produziu três recibos após gate; mínimo de palavras/linhas confirmado por evidência. Fornecedor determinístico de envelope utilizou três recibos versus quatro na ordem original, feedback por missão. Não é CAIN real.

51 arquivos alterados ou criados nos três repositórios, 150 blobs anteriores preservados por SHA; main intacta e três PRs em rascunho. Três documentos Word de três páginas, seis desenhos incorporados e seis fontes DOT editáveis; render e árvore remota conferidos.

| Projeto | Candidato | Commit | Arquitetura Word | Evidência |
|---|---|---|---|---|
| ÍMPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [39aeb6eadaf5](https://github.com/douglascorreacavasso/-MPETO/commit/39aeb6eadaf5e41540578f61a50124008e2e7fd5) | [Word com desenhos](https://github.com/douglascorreacavasso/-MPETO/blob/39aeb6eadaf5e41540578f61a50124008e2e7fd5/documentos/ARQUITETURA-D8.docx) | [Prova D8](https://github.com/douglascorreacavasso/-MPETO/blob/39aeb6eadaf5e41540578f61a50124008e2e7fd5/documentos/VERIFICACAO-D8.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [9aa6aaa085d1](https://github.com/douglascorreacavasso/EXEGESE/commit/9aa6aaa085d162017d9297bfcb3ab23b1bceb97c) | [Word com desenhos](https://github.com/douglascorreacavasso/EXEGESE/blob/9aa6aaa085d162017d9297bfcb3ab23b1bceb97c/documentos/ARQUITETURA-D8.docx) | [Prova D8](https://github.com/douglascorreacavasso/EXEGESE/blob/9aa6aaa085d162017d9297bfcb3ab23b1bceb97c/documentos/VERIFICACAO-D8.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [46e574fa99d3](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/46e574fa99d371ea03deea89f95ba9146b46ffa6) | [Word com desenhos](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/46e574fa99d371ea03deea89f95ba9146b46ffa6/documentos/ARQUITETURA-D8.docx) | [Prova D8](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/46e574fa99d371ea03deea89f95ba9146b46ffa6/documentos/VERIFICACAO-D8.md) |

Limites: teto por carteira de passos, não CPU/RAM nem orçamento global de máquina; pesos definidos na política, não prioridade aprendida. Sem adaptador Windows nativo, BIM, CAIN/Ollama real, CI remoto, instalação física ou merge. Sem shell arbitrário nem escrita em alvos. Próximo: supervisor/cancelamento coordenado, prioridade por prazo e estimativa verificável, clarificação de critérios incompletos, laboratório Windows autorizado.

## D9 — 0.1.0-d9.candidate.1 — 28/12/2026

**ÍMPETO:** supervisor cooperativo de carteira com política D8, prioridade opcional por menor folga estimada: prazo relativo declarado menos tempo decorrido e tarefas restantes × segundos/tarefa declarados; pesos/cursor D8 desempata. Intenção de cancelamento persistida antes da propagação, reconciliação idempotente, recibos preservados. Reserva pendente ou dono presente mantém paused; proprietário expirado só após confirmação de encerramento, não remoção de lease ativa. Tarefa despachada sem confirmação fica uncertain. Sem reembolso ou kill de I/O em curso.

**EXEGESE:** diagnóstico estático correlacionado de campos faltantes/inválidos, extras não ecoados, orçamento, catálogo, critério desconhecido e seed ambíguo. Sem comando ou alteração da missão, correção em novo registro autorizado e gate D8 independente. **Executor:** sonda candidata Windows por handle de raiz confiável, NtCreateFile relativo, verificação de identidade, atributos, links, volume, 1 MiB e duas observações, sem catálogo/RPC Windows; script de ensaio nativo opt-in ainda não rodado. POSIX D8 intacto.

**201 testes locais aprovados** (181 anteriores + 20 novos: 52 EXEGESE, 53 Executor, 96 integração), três regressões D0. Linux/Python 3.12.16. Duas missões de prazos 120/20 s, 5 s por tarefa: a segunda recebe as duas primeiras reservas antes/depois de reabrir banco. Cancelamento antes da ativação: 0 reservas; durante serviços: 1 reserva, 0 recibos; durante despacho: 1 recibo preservado, outras canceladas. Reserva interrompida sem reembolso, dono expirado requer confirmação, despacho sem recibo uncertain. Worker real diagnostica campo faltante sem despacho; objetivo corrigido e aprovado gera três recibos. Double de API Windows testa rejeições e duas observações; não prova nativa.

49 arquivos alterados/criados e 175 blobs anteriores preservados por SHA nos três repositórios. Três documentos Word de três páginas e seis desenhos incorporados, fontes DOT e Markdown/Mermaid preservados; renderização conferida. Main intacta, PRs em rascunho.

| Projeto | Candidato | Commit | Arquitetura Word | Evidência |
|---|---|---|---|---|
| ÍMPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [17ca98db8ddd](https://github.com/douglascorreacavasso/-MPETO/commit/17ca98db8ddd3dfe3ea693e34617243fa6544e7d) | [Word com desenhos](https://github.com/douglascorreacavasso/-MPETO/blob/17ca98db8ddd3dfe3ea693e34617243fa6544e7d/documentos/ARQUITETURA-D9.docx) | [Prova D9](https://github.com/douglascorreacavasso/-MPETO/blob/17ca98db8ddd3dfe3ea693e34617243fa6544e7d/documentos/VERIFICACAO-D9.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [81407323d9d1](https://github.com/douglascorreacavasso/EXEGESE/commit/81407323d9d14d5b565cd0babd871e6d46e7aa49) | [Word com desenhos](https://github.com/douglascorreacavasso/EXEGESE/blob/81407323d9d14d5b565cd0babd871e6d46e7aa49/documentos/ARQUITETURA-D9.docx) | [Prova D9](https://github.com/douglascorreacavasso/EXEGESE/blob/81407323d9d14d5b565cd0babd871e6d46e7aa49/documentos/VERIFICACAO-D9.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [554163b11bc5](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/554163b11bc557fb96d4d17d209199aae00443a5) | [Word com desenhos](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/554163b11bc557fb96d4d17d209199aae00443a5/documentos/ARQUITETURA-D9.docx) | [Prova D9](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/554163b11bc557fb96d4d17d209199aae00443a5/documentos/VERIFICACAO-D9.md) |

Limites: prazo é prioridade, não garantia; estimativa não aprendida, cancelamento cooperativo e não transação distribuída, sem daemon. Windows candidato isolado, sem homologação, catálogo/recibos/RPC nativos; [plano/ensaio D9](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/554163b11bc557fb96d4d17d209199aae00443a5/documentos/ADAPTADOR-WINDOWS-D9.md). BIM/CAIN/Ollama real, CI remota, instalação física, escrita nos alvos e merge pendentes. Próximo: avaliação comparativa e estimativa observada, supervisor de ativação persistente e novas famílias de objetivos, ensaio Windows real autorizado e gate de promoção.

## D10 — 0.1.0-d10.candidate.1 — 28/12/2026

**ÍMPETO:** sessão persistente ativada localmente com ID, quantum e teto de ticks imutáveis; uma sessão aberta por carteira. Consumo e reserva D8 juntos antes de serviços, retomada explicitamente autorizada sem reembolso, execução direta bloqueada enquanto aberta. Cancelamento cooperativo D9 preservado. Estimativa opcional de duração baseada em recibos revalidados, deduplicação por missão/tarefa e escopo completo/capacidade, p75 das últimas 64, mínimo três, piso 1 s, fallback declarado. Não mede tempo fim a fim nem garante prazo.

**EXEGESE:** duas famílias estáticas novas (SHA-256 esperado e tamanho máximo), diagnóstico e prévia. Alternativas de seed geradas de critérios declarados; índice escolhido explicitamente e validado, gate ÍMPETO preservado. **Executor:** perfil estrito opcional POSIX por critério/ID/inputs/escopo, catálogo mínimo e verificação independente após duas observações. Binding distingue perfil legado/estrito. Sonda WindowsMissionProbe aplica os mesmos grants antes do handle D9, retorna candidato e critério sem recibo/RPC/catálogo; recusa listagem e dependências sem prova. Native Windows não testado.

**222 testes locais aprovados** (201 anteriores + 21 novos: 58 EXEGESE, 60 Executor, 104 integração), três regressões D0. Linux/Python 3.12.16. Sessão com teto dois persistida entre chamadas, exatamente dois ticks; interrupção simulada consumiu primeiro e recuperação permitiu um recibo no segundo. Três amostras reais deduplicadas, fallback em outro projeto. Comparação simples de orçamento dois: ponderada 1+1 recibos; prazo 0+2 e missão urgente concluída. Não é benchmark geral. Verificação de digest/limite divergentes não conclui; worker estrito em missão com dois seeds e escolha explícita gerou três recibos. POSIX real; double Windows comprova fluxo lógico, não FFI.

55 arquivos alterados/criados e 193 blobs anteriores preservados por SHA nos três repositórios. Três Word de três páginas com seis diagramas incorporados, fontes DOT editáveis, Markdown/Mermaid, perfil e evidências. Renderização e árvores verificadas; main intacta, PRs em rascunho.

| Projeto | Candidato | Commit | Arquitetura Word | Evidência |
|---|---|---|---|---|
| ÍMPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [dbe524412f35](https://github.com/douglascorreacavasso/-MPETO/commit/dbe524412f3508c1a75e1366103db0fb962e0076) | [Word com desenhos](https://github.com/douglascorreacavasso/-MPETO/blob/dbe524412f3508c1a75e1366103db0fb962e0076/documentos/ARQUITETURA-D10.docx) | [Prova D10](https://github.com/douglascorreacavasso/-MPETO/blob/dbe524412f3508c1a75e1366103db0fb962e0076/documentos/VERIFICACAO-D10.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [f2fb78e380da](https://github.com/douglascorreacavasso/EXEGESE/commit/f2fb78e380daae1424797a111107865075eb0e53) | [Word com desenhos](https://github.com/douglascorreacavasso/EXEGESE/blob/f2fb78e380daae1424797a111107865075eb0e53/documentos/ARQUITETURA-D10.docx) | [Prova D10](https://github.com/douglascorreacavasso/EXEGESE/blob/f2fb78e380daae1424797a111107865075eb0e53/documentos/VERIFICACAO-D10.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [eecca416e19f](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/eecca416e19ff865127bcd75d851378f8f8abdd7) | [Word com desenhos](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/eecca416e19ff865127bcd75d851378f8f8abdd7/documentos/ARQUITETURA-D10.docx) | [Prova D10](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/eecca416e19ff865127bcd75d851378f8f8abdd7/documentos/VERIFICACAO-D10.md) |

Limites: sem daemon, previsão fim a fim, holdout amplo ou integração real BIM/CAIN/Ollama. Perfil estrito estático e opt-in; não conhece DAG aprovado, gate ÍMPETO continua. Windows isolado sem prova nativa, binding, RPC, recibos ou catálogo; [plano/ensaio D10](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/eecca416e19ff865127bcd75d851378f8f8abdd7/documentos/ADAPTADOR-WINDOWS-D10.md). CI remota, instalação física, escrita nos alvos e merge pendentes. Próximo: supervisão por eventos autorizados, medidas fim a fim e comparação maior, novas famílias/referências, ensaio Windows real e gate de promoção.

## D11 — eventos, referências e escrita reversível (28/12/2026)

- ÍMPETO: regra local imutável de carteira D8 e cota; sinal exato ou relógio UTC único, fila persistente, deduplicação, claim anterior ao despacho e ID D10 reservado. Revogação e cancelamento cooperativo separados. Medição observada de fila e tempo total; poll do hospedeiro, não daemon.
- EXEGESE: resolução literal exata/prefixo de nomes sobre snapshot de listagem concluída, cruzamento mission/command/result/evidência por hash, escopo e tarefa; resultado único, ambíguo ou ausente, sem nova leitura ou autoridade. Worker conferido por recomputação.
- Executor: criação real de .txt até 64 KiB em sandbox POSIX exclusiva 0700, hash e identidade verificados, journal SQLite fora da raiz, O_EXCL/O_NOFOLLOW, fsync e rollback apenas do próprio artefato. Estados incertos bloqueados sem repetição. API opt-in separada de RPC/catálogo.
- 246/246 testes unitários e integração: 64 EXEGESE, 69 Executor e 113 integração (24 novos + 222 regressões). Três verificações D0 de formato adicionais. Ensaio pareado com 3 ticks/3 recibos por modo, evento e manual, sem generalizar. 47 arquivos novos/alterados nos três candidatos; hashes de todos os arquivos e preservação de blobs anteriores conferidos. Três Word D11, seis desenhos incorporados, três páginas por documento renderizadas e conferidas. As branches main permanecem inalteradas; PRs draft.

| Programa | PR candidato | Commit | Word D11 | Evidência |
|---|---|---|---|---|
| ÍMPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [69a5cdc62db3](https://github.com/douglascorreacavasso/-MPETO/commit/69a5cdc62db3346dd39b7a104eb0624d0e433fd8) | [Word com desenhos](https://github.com/douglascorreacavasso/-MPETO/blob/69a5cdc62db3346dd39b7a104eb0624d0e433fd8/documentos/ARQUITETURA-D11.docx) | [Prova D11](https://github.com/douglascorreacavasso/-MPETO/blob/69a5cdc62db3346dd39b7a104eb0624d0e433fd8/documentos/VERIFICACAO-D11.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [ad8b8ea2e44b](https://github.com/douglascorreacavasso/EXEGESE/commit/ad8b8ea2e44bc5ddf65b5ea9fb970e5cd6c62ae1) | [Word com desenhos](https://github.com/douglascorreacavasso/EXEGESE/blob/ad8b8ea2e44bc5ddf65b5ea9fb970e5cd6c62ae1/documentos/ARQUITETURA-D11.docx) | [Prova D11](https://github.com/douglascorreacavasso/EXEGESE/blob/ad8b8ea2e44bc5ddf65b5ea9fb970e5cd6c62ae1/documentos/VERIFICACAO-D11.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [196829ea0468](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/196829ea0468e6ec87042b38e7156509e82fe478) | [Word com desenhos](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/196829ea0468e6ec87042b38e7156509e82fe478/documentos/ARQUITETURA-D11.docx) | [Prova D11](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/196829ea0468e6ec87042b38e7156509e82fe478/documentos/VERIFICACAO-D11.md) |

Limites: não é serviço em background, fonte é rótulo local e não autenticação; revogação não mata chunk já admitido; snapshot não comprova existência atual; hash não é assinatura. Sandbox exclusiva confiável, sem defesa contra processo hostil do mesmo UID, verificação/unlink não atômicos. Windows nativo, integração real BIM/CAIN, CI, instalação e homologação pendentes. D12 proposta: serviço local opt-in e parada, revalidação mediante nova missão, reconciliação explícita de estados incertos e bancada Windows autorizada.

## D12 — serviço local, revalidação e reconciliação (28/12/2026)

- ÍMPETO: LocalEventService em thread local não daemon, configuração imutável e aprovada vinculada à regra D11, carteira e caminhos dos bancos; journal separado com proprietário, cota cumulativa de polls, stop e motivos. Reserva anterior ao poll, espera configurada, encerramento por terminal/cotas/revogação, parada cooperativa e retomada explícita. Recuperar proprietário só com confirmação de parada; reserva D8 exige reconciliação separada. Ensaio real por relógio: um poll, um passo reservado, carteira concluída. Teste integrado com três tarefas: três polls e três recibos; parada após primeiro e retomada mantém total.
- EXEGESE: revalidação com duas missões distintas do mesmo escopo e journals verificados. Nome anterior único ou seleção explícita dos candidatos; comparação com novo snapshot, status confirmed/ambiguous/changed/missing/clarification_required/previous_missing, authority=false. Teste integrado com dois nomes anteriores, um removido e outro confirmado, apenas um recibo por missão. Sem nova leitura automática, identidade ou autoridade.
- Executor: identidade de artefato gravada no journal antes de escrever; inspect_recovery e reconcile exclusivamente local em sandbox POSIX. Aprovação e confirmação de parada exigidas. Conteúdo/identidade verificados + fsync permitem created; ausência observada permite abandoned ou rolled_back; desconhecido/parcial/divergente bloqueado. Nenhuma recriação/remoção na reconciliação. Falhas injetadas de escrita, fsync e unlink em arquivos temporários reais. Nova bancada Windows opt-in reúne D9/D10 e registra por ensaio, mas recusou execução no Linux; Windows nativo não comprovado.
- 269/269 testes unitários e integração: 70 EXEGESE, 79 Executor e 120 integração (23 novos + 246 regressões). Três verificações D0 adicionais. 48 arquivos novos/alterados nos três candidatos; hashes conferidos, arquivos anteriores preservados. Três Word D12 (seis diagramas incorporados e nove páginas renderizadas e conferidas); fontes DOT e Mermaid. PRs draft; main inalteradas.

| Programa | PR candidato | Commit | Word D12 | Evidência |
|---|---|---|---|---|
| ÍMPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [cdc484aeef4e](https://github.com/douglascorreacavasso/-MPETO/commit/cdc484aeef4e90478997da2e182705334d00e129) | [Word com desenhos](https://github.com/douglascorreacavasso/-MPETO/blob/cdc484aeef4e90478997da2e182705334d00e129/documentos/ARQUITETURA-D12.docx) | [Prova D12](https://github.com/douglascorreacavasso/-MPETO/blob/cdc484aeef4e90478997da2e182705334d00e129/documentos/VERIFICACAO-D12.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [1d00754db1e8](https://github.com/douglascorreacavasso/EXEGESE/commit/1d00754db1e8135d79e7446fceffb4418c9a5e65) | [Word com desenhos](https://github.com/douglascorreacavasso/EXEGESE/blob/1d00754db1e8135d79e7446fceffb4418c9a5e65/documentos/ARQUITETURA-D12.docx) | [Prova D12](https://github.com/douglascorreacavasso/EXEGESE/blob/1d00754db1e8135d79e7446fceffb4418c9a5e65/documentos/VERIFICACAO-D12.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [37f6c26dc438](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/37f6c26dc4382034d5c5a4168afac6a4c2c262ad) | [Word com desenhos](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/37f6c26dc4382034d5c5a4168afac6a4c2c262ad/documentos/ARQUITETURA-D12.docx) | [Prova D12](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/37f6c26dc4382034d5c5a4168afac6a4c2c262ad/documentos/VERIFICACAO-D12.md) |

Limites: thread local finita, sem instalação, boot automático, daemon desprendido, rede ou autoridade ampliada. Cota de polls não reembolsada; fábrica/journals confiáveis, uma instância de serviço por regra; stop não interrompe chunk admitido. Snapshots não comprovam identidade, sequência temporal ou existência atual. Reconciliação exige confirmação externa de parada e raiz exclusiva POSIX; ausência não comprova autoria. CI remota, homologação, BIM/CAIN reais e bancada Windows nativa pendentes. D13 proposta: host local com painel/controle de ciclo de vida, testes de interrupção real de processo e identidade observada autorizada; ampliar reversibilidade somente após validação.

## D13 — painel, fingerprints e rollback em grupo (28/12/2026)

- ÍMPETO: ServicePanel CLI/JSON, leitura de journal existente, status do serviço e observação opcional de orçamento/eventos. Revisão de geração e CAS SQLite impedem controle obsoleto. Stop cooperativo; recover exige confirmação externa de parada, com auditoria de controle aceito; D8 separado. Ensaio de interrupção real via os._exit(71) após reserva: o processo pai observou proprietário e reserva pendentes; recuperou serviço e D8 explicitamente, ao final três polls/passos reservados, dois recibos efetivos sem reembolso.
- EXEGESE: comparação de fingerprints verificados de duas missões estáticas SHA-256 distintas no mesmo escopo. Nome igual ou diferente e same_content/different_content por SHA e bytes, physical_identity_proven=false, authority=false. ÍMPETO revalida provas do journal e recompõe resultado do worker. Ensaio real: cópia de conteúdo com nome distinto e arquivo de mesmo nome alterado, um recibo por missão.
- Executor: preview_rollback de até 16 tarefas em ordem explícita, plano hash vinculado à sandbox e missão. Bloqueio integral antes de efeitos se prévia inválida/desatualizada; rollback_batch aprovado, revalida cada item, verifica ausência, para no primeiro desvio e informa parcial. Não atômico. Três ensaios com subprocessos realmente encerrados: criação completa após fsync recuperada; escrita de um byte bloqueada sem adoção; rollback após unlink e fsync reconciliado por ausência. Somente diretórios temporários POSIX.
- 289/289 testes unitários e integração (76 EXEGESE, 87 Executor, 126 integração), 20 novos + 269 regressões. Três verificações D0 adicionais. 47 arquivos novos/alterados nos três candidatos; hashes de árvore conferidos, anteriores preservados. Três Word D13 com seis desenhos e nove páginas renderizadas/conferidas, fontes DOT e Mermaid. PRs draft e main intactas.

| Programa | PR candidato | Commit | Word D13 | Evidência |
|---|---|---|---|---|
| ÍMPETO | [PR #1](https://github.com/douglascorreacavasso/-MPETO/pull/1) | [f3f5dfc40e62](https://github.com/douglascorreacavasso/-MPETO/commit/f3f5dfc40e62c2cbabdbcae0f10eb4428666cb91) | [Word com desenhos](https://github.com/douglascorreacavasso/-MPETO/blob/f3f5dfc40e62c2cbabdbcae0f10eb4428666cb91/documentos/ARQUITETURA-D13.docx) | [Prova D13](https://github.com/douglascorreacavasso/-MPETO/blob/f3f5dfc40e62c2cbabdbcae0f10eb4428666cb91/documentos/VERIFICACAO-D13.md) |
| EXEGESE | [PR #1](https://github.com/douglascorreacavasso/EXEGESE/pull/1) | [7b1ecb950f5f](https://github.com/douglascorreacavasso/EXEGESE/commit/7b1ecb950f5f1d18c0f7b6e39e1b4f2a018ea6ad) | [Word com desenhos](https://github.com/douglascorreacavasso/EXEGESE/blob/7b1ecb950f5f1d18c0f7b6e39e1b4f2a018ea6ad/documentos/ARQUITETURA-D13.docx) | [Prova D13](https://github.com/douglascorreacavasso/EXEGESE/blob/7b1ecb950f5f1d18c0f7b6e39e1b4f2a018ea6ad/documentos/VERIFICACAO-D13.md) |
| EXECUTOR-UNIVERSAL | [PR #1](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/pull/1) | [45f594f9b956](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/45f594f9b956aae60c76453ac246a958a7de8ac5) | [Word com desenhos](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/45f594f9b956aae60c76453ac246a958a7de8ac5/documentos/ARQUITETURA-D13.docx) | [Prova D13](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/45f594f9b956aae60c76453ac246a958a7de8ac5/documentos/VERIFICACAO-D13.md) |

Limites: painel CLI/JSON, sem GUI/serviço do SO, boot ou autenticação de rede. Revisão não é credencial; operador deve confirmar processo/filhos parados; observação de dois bancos não atômica. Fingerprint não prova inode, renomeação, autoria ou existência atual. Rollback em grupo não é transação conjunta, pode ter efeitos parciais; resultado de lote não é journal próprio, estados por artefato preservados. Raiz POSIX exclusiva, mesma UID confiável e stat/unlink não atômicos. Ensaios não equivalem a perda elétrica. Windows real, BIM/CAIN real, CI e homologação pendentes. D14 proposta: interface visual do host e identidade de instalação, observação autorizada de objeto físico, journal de lote durável e recuperação explícita.

## D14-design.1 — revisão da arquitetura lógica e visual (28/12/2026)

Douglas solicitou interromper a expansão funcional e concentrar o trabalho na lógica e nas telas. A proposta funcional D14 anterior fica adiada; esta revisão é exclusivamente documental. Runtime permanece 0.1.0-d13.candidate.1. Sem mudança de programas, testes, VERSION ou contratos operacionais.

| Programa | Commit documental | Documento Word | Arquitetura | Maquetes | Verificação |
|---|---|---|---|---|---|
| ÍMPETO | [baee43a2536d](https://github.com/douglascorreacavasso/-MPETO/commit/baee43a2536dc2632fdf36ff7481000bfce086f4) | [Word: 16 páginas, 8 figuras](https://github.com/douglascorreacavasso/-MPETO/blob/baee43a2536dc2632fdf36ff7481000bfce086f4/documentos/ARQUITETURA-D14.docx) | [Lógica](https://github.com/douglascorreacavasso/-MPETO/blob/baee43a2536dc2632fdf36ff7481000bfce086f4/documentos/ARQUITETURA-LOGICA-D14.md) | [Telas](https://github.com/douglascorreacavasso/-MPETO/blob/baee43a2536dc2632fdf36ff7481000bfce086f4/documentos/TELAS-D14.md) | [Evidências](https://github.com/douglascorreacavasso/-MPETO/blob/baee43a2536dc2632fdf36ff7481000bfce086f4/documentos/VERIFICACAO-D14.md) |
| EXEGESE | [8b0433b84ffd](https://github.com/douglascorreacavasso/EXEGESE/commit/8b0433b84ffd053d247a9716d6ca5be821985e74) | [Word: 16 páginas, 8 figuras](https://github.com/douglascorreacavasso/EXEGESE/blob/8b0433b84ffd053d247a9716d6ca5be821985e74/documentos/ARQUITETURA-D14.docx) | [Lógica](https://github.com/douglascorreacavasso/EXEGESE/blob/8b0433b84ffd053d247a9716d6ca5be821985e74/documentos/ARQUITETURA-LOGICA-D14.md) | [Telas](https://github.com/douglascorreacavasso/EXEGESE/blob/8b0433b84ffd053d247a9716d6ca5be821985e74/documentos/TELAS-D14.md) | [Evidências](https://github.com/douglascorreacavasso/EXEGESE/blob/8b0433b84ffd053d247a9716d6ca5be821985e74/documentos/VERIFICACAO-D14.md) |
| Executor Universal | [3f1053ce9750](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/3f1053ce975016bceb1ded4138e9868066d85ae1) | [Word: 16 páginas, 8 figuras](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/3f1053ce975016bceb1ded4138e9868066d85ae1/documentos/ARQUITETURA-D14.docx) | [Lógica](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/3f1053ce975016bceb1ded4138e9868066d85ae1/documentos/ARQUITETURA-LOGICA-D14.md) | [Telas](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/3f1053ce975016bceb1ded4138e9868066d85ae1/documentos/TELAS-D14.md) | [Evidências](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/3f1053ce975016bceb1ded4138e9868066d85ae1/documentos/VERIFICACAO-D14.md) |

A documentação consolida os papéis, entradas e saídas, algoritmo, fluxo de decisão, estados, dependências, persistência, aprendizado e encerramento por provas. A arquitetura-alvo está explicitamente separada das regras D13. Cada programa tem três áreas principais e painel lateral de configuração/controle; 12 maquetes estáticas no total, não GUI implementada. 12 diagramas embutidos (3 representam o mesmo fluxo conjunto), fontes DOT/Mermaid; 48 páginas Word renderizadas. 289 testes D13 repetidos com sucesso (76 EXEGESE, 87 Executor, 126 ÍMPETO), três verificações D0 adicionais. Sem homologação Windows/BIM/CAIN real ou instalação.

**Prioridade seguinte:** revisar lacunas lógicas e critérios de aceite A1–A5, formalizar decisão e provar cenários de falha/retomada antes de estender capacidades ou implementar interfaces. Nenhum merge em main.

## D15 — revisão da lógica operacional (28/12/2026)

Candidato `0.1.0-d15.candidate.1`, sucessor operacional D13 e documental D14. Sem aumento do catálogo, API, schema, banco ou telas; as maquetes D14 permanecem intactas.

| Programa | Commit fixado | Suplemento Word | Regra de decisão | Evidência |
|---|---|---|---|---|
| ÍMPETO | [16b7b28d3696](https://github.com/douglascorreacavasso/-MPETO/commit/16b7b28d3696041791ec6b8929f97bb27d2a23e5) | [Word (3 páginas, 1 desenho)](https://github.com/douglascorreacavasso/-MPETO/blob/16b7b28d3696041791ec6b8929f97bb27d2a23e5/documentos/ARQUITETURA-D15.docx) | [Lógica](https://github.com/douglascorreacavasso/-MPETO/blob/16b7b28d3696041791ec6b8929f97bb27d2a23e5/documentos/ARQUITETURA-LOGICA-D15.md) | [134/134, 8 novos](https://github.com/douglascorreacavasso/-MPETO/blob/16b7b28d3696041791ec6b8929f97bb27d2a23e5/documentos/VERIFICACAO-D15.md) |
| EXEGESE | [85b7c7f67562](https://github.com/douglascorreacavasso/EXEGESE/commit/85b7c7f67562d2ced54b3c09796e3210fada60ef) | [Word (3 páginas, 1 desenho)](https://github.com/douglascorreacavasso/EXEGESE/blob/85b7c7f67562d2ced54b3c09796e3210fada60ef/documentos/ARQUITETURA-D15.docx) | [Lógica](https://github.com/douglascorreacavasso/EXEGESE/blob/85b7c7f67562d2ced54b3c09796e3210fada60ef/documentos/ARQUITETURA-LOGICA-D15.md) | [83/83, 7 novos](https://github.com/douglascorreacavasso/EXEGESE/blob/85b7c7f67562d2ced54b3c09796e3210fada60ef/documentos/VERIFICACAO-D15.md) |
| Executor Universal | [8d50c9671376](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/8d50c967137672ce29372d2a19f76ebac886819f) | [Word (3 páginas, 1 desenho)](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/8d50c967137672ce29372d2a19f76ebac886819f/documentos/ARQUITETURA-D15.docx) | [Lógica](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/8d50c967137672ce29372d2a19f76ebac886819f/documentos/ARQUITETURA-LOGICA-D15.md) | [94/94, 7 novos](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/8d50c967137672ce29372d2a19f76ebac886819f/documentos/VERIFICACAO-D15.md) |

- ÍMPETO distingue observação válida de meta atingida, mantém prova negativa válida e não declara busca esgotada enquanto há candidatos selecionados não observados. Descendentes bloqueiam; independentes podem continuar.
- EXEGESE recusa dependências com tipo inadequado e só ensina alias explicitamente confirmado com prova semântica compatível com o comando recompilado e catálogo copiado.
- Executor revalida recibos persistidos, predecessores e observações novas; não repete I/O para reparar recibo divergente. Predecessores armazenados não guardam todos os inputs originais; hash não autentica origem.

**311/311 testes locais aprovados:** 289 anteriores + 22 D15; três verificações D0 adicionais. Quatro schemas 1.0.0 mantidos e o mesmo validador puro replicado nos três programas. Três Word renderizados, nove páginas e três diagramas novos com fontes DOT/Mermaid. Histórico D13 e documentos D14 preservados. Sem migração retroativa, GUI construída, homologação Windows/BIM/CAIN real ou instalação. Nenhum merge em main.

**Prioridade seguinte:** aprofundar decomposição de objetivos e invariantes da fila de missão, verificar contradições, dependências e término com provas; não expandir capacidades.

## D16 — coerência de critérios e término da fila (28/12/2026)

Candidato `0.1.0-d16.candidate.1`. Revisão lógica sem ampliar catálogo, esquema, armazenamento, API ou maquetes D14. Validador de provas D15 inalterado.

| Programa | Commit fixado | Suplemento Word | Regra lógica | Evidência |
|---|---|---|---|---|
| ÍMPETO | [24a76336acd9](https://github.com/douglascorreacavasso/-MPETO/commit/24a76336acd9776dcfd1889211ac366acee24401) | [Word (3 páginas, 2 desenho(s))](https://github.com/douglascorreacavasso/-MPETO/blob/24a76336acd9776dcfd1889211ac366acee24401/documentos/ARQUITETURA-D16.docx) | [Lógica](https://github.com/douglascorreacavasso/-MPETO/blob/24a76336acd9776dcfd1889211ac366acee24401/documentos/ARQUITETURA-LOGICA-D16.md) | [148/148, 14 novos](https://github.com/douglascorreacavasso/-MPETO/blob/24a76336acd9776dcfd1889211ac366acee24401/documentos/VERIFICACAO-D16.md) |
| EXEGESE | [e69aa9bd50eb](https://github.com/douglascorreacavasso/EXEGESE/commit/e69aa9bd50eb84eec3fbcf027ede9086c30d42cf) | [Word (2 páginas, 1 desenho(s))](https://github.com/douglascorreacavasso/EXEGESE/blob/e69aa9bd50eb84eec3fbcf027ede9086c30d42cf/documentos/ARQUITETURA-D16.docx) | [Lógica](https://github.com/douglascorreacavasso/EXEGESE/blob/e69aa9bd50eb84eec3fbcf027ede9086c30d42cf/documentos/ARQUITETURA-LOGICA-D16.md) | [86/86, 3 novos](https://github.com/douglascorreacavasso/EXEGESE/blob/e69aa9bd50eb84eec3fbcf027ede9086c30d42cf/documentos/VERIFICACAO-D16.md) |
| Executor Universal | [61ebeb55a650](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/61ebeb55a650a2a7de788395784d8c7897274afd) | [Word (2 páginas, 1 desenho(s))](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/61ebeb55a650a2a7de788395784d8c7897274afd/documentos/ARQUITETURA-D16.docx) | [Lógica](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/61ebeb55a650a2a7de788395784d8c7897274afd/documentos/ARQUITETURA-LOGICA-D16.md) | [97/97, 3 novos](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/61ebeb55a650a2a7de788395784d8c7897274afd/documentos/VERIFICACAO-D16.md) |

- Critérios estáticos do contrato 1.0.0 são conjuntivos. Verificador puro replicado: tamanho exato/limites, SHA-256 incompatíveis e mínimos conservadores de bytes por contagem. Caminhos distintos continuam independentes; ordem e IDs não mudam. Compatibilidade não garante satisfatibilidade ou snapshot comum.
- ÍMPETO recusa antes de registro e reduz bloqueios em cadeia até ponto fixo; o quantum limita trabalho de tarefa, não transições internas. Prova de match/exhausted observada no prazo mantém resultado quando o loop recebe stop; novas ondas não são materializadas depois do stop/prazo. Retomada resolve descoberta entre commit e atualização de fase; lista vazia tardia não prova esgotamento no prazo.
- EXEGESE diagnostica `contradictory_criteria` e recusa a prévia estática sem reescrever objetivo. Executor aplica recusa independente em `StaticGrants` opt-in antes de abrir raiz/banco; perfil não estrito mantém regras anteriores.

**331/331 testes locais aprovados:** 311 regressões + 20 novos; 17 dos 20 novos falharam na baseline D15; três verificações D0 adicionais. Sete páginas Word renderizadas no LibreOffice, quatro novos diagramas e fontes DOT/Mermaid. Histórico D15, maquetes D14 e contratos anteriores byte a byte preservados. Sem migração de registros; replanejar critérios antigos incompatíveis será recusado. O cancelamento da carteira usa protocolo próprio. Sem homologação Windows/BIM/CAIN e sem merge em main.

**Prioridade seguinte:** reforçar invariantes da seleção e retomada de tarefas, incluindo estados de recuperação e consistência dos relatórios no limite entre missão e carteira; não ampliar capacidades.

## D17 — continuidade, recuperação e reconciliação de indisponibilidade

28/12/2026. Candidato 0.1.0-d17.candidate.1. Baseline D16 preservada. A rodada corrige lógica existente, sem ampliar escopo.

| Programa | Commit candidato | Testes | Novos | Word |
|---|---|---:|---:|---|
| ÍMPETO | [1d5fa85d806f](https://github.com/douglascorreacavasso/-MPETO/commit/1d5fa85d806fcd0defdaea0b0b0bcd4104b8227c) | 164/164 | 16 | [ARQUITETURA-D17.docx](https://github.com/douglascorreacavasso/-MPETO/blob/1d5fa85d806fcd0defdaea0b0b0bcd4104b8227c/documentos/ARQUITETURA-D17.docx) (3 páginas, 2 desenhos) |
| EXEGESE | [16060db65a2a](https://github.com/douglascorreacavasso/EXEGESE/commit/16060db65a2a99bf70316ebb06dc3df362a04ec1) | 89/89 | 3 | [ARQUITETURA-D17.docx](https://github.com/douglascorreacavasso/EXEGESE/blob/16060db65a2a99bf70316ebb06dc3df362a04ec1/documentos/ARQUITETURA-D17.docx) (2 páginas, 1 desenhos) |
| Executor Universal | [1e9f73e4313b](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/1e9f73e4313b68aabad83ff475a7229e986fee73) | 100/100 | 3 | [ARQUITETURA-D17.docx](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/1e9f73e4313b68aabad83ff475a7229e986fee73/documentos/ARQUITETURA-D17.docx) (2 páginas, 1 desenhos) |

**353/353 testes locais aprovados (331 regressões + 22 novos); três verificações D0 adicionais.** 17 dos 22 novos casos falharam contra a baseline D16. Word: sete páginas e quatro desenhos incorporados, com fontes DOT/Mermaid e verificação visual.

- ÍMPETO: indisponibilidade de tradução preserva pending, sem tentativa de execução; outras tarefas aptas continuam. Lookup indisponível conserva dispatching e comando original, não equivale a ausência confirmada de recibo; não há reexecução automática nesse caso, inclusive no limite de tentativas. Recusa no replay não demonstra ausência de efeito anterior; despacho sem comando persistido permanece uncertain.
- Carteira: reserva D8 deferida não reembolsa saldo; outras missões podem seguir. A missão deferida espera nova invocação autorizada (mesmo que outra tarefa dela esteja pronta fora do quantum). Sem reserva, fluxo legado também evita repetir imediatamente a missão.
- EXEGESE e Executor: falha de acesso do SO que escapa da operação é unavailable, não denied. Recusa explícita permanece denied. D16 contradictory_criteria chega corretamente ao cliente; índices são revalidados e dependências não são convertidas de strings em listas de caracteres.
- Ensaio integrado com subprocesso real: banco do EXEGESE inacessível, tarefas pendentes preservadas; após restauro, missão conclui mediante retomada autorizada. Outros casos verificam consulta indisponível, identidade do recibo, limites e orçamento.

**Limites:** quatro schemas, prova D15, lógica D16, telas/maquetes D14 e testes anteriores preservados. Sem migração, nova capacidade, tela, adaptador, daemon ou autorização adicional. Sem garantia de recuperação de infraestrutura; não homologado no Windows, BIM ou CAIN. Main preservada; PRs candidatas abertas, sem merge.

**Prioridade seguinte:** revisar invariantes e relatórios em interrupções abruptas, sem ampliar funcionalidades.

## D18 — consistência de prova, identidade e recuperação

28/12/2026. Candidato 0.1.0-d18.candidate.1; publicado em 29/12/2026. Baseline D17 preservada. Correção de lógica existente.

| Programa | Commit candidato | Testes | Novos | Word |
|---|---|---:|---:|---|
| ÍMPETO | [3ddfce75b774](https://github.com/douglascorreacavasso/-MPETO/commit/3ddfce75b774280e83ae310f6df887571659b948) | 172/172 | 8 | [ARQUITETURA-D18.docx](https://github.com/douglascorreacavasso/-MPETO/blob/3ddfce75b774280e83ae310f6df887571659b948/documentos/ARQUITETURA-D18.docx) (3 páginas, 2 desenhos) |
| EXEGESE | [5b24ab0d6751](https://github.com/douglascorreacavasso/EXEGESE/commit/5b24ab0d6751451ee2b3ba0f888d9fb3dbda47b8) | 92/92 | 3 | [ARQUITETURA-D18.docx](https://github.com/douglascorreacavasso/EXEGESE/blob/5b24ab0d6751451ee2b3ba0f888d9fb3dbda47b8/documentos/ARQUITETURA-D18.docx) (2 páginas, 1 desenhos) |
| Executor Universal | [232fd8eca38b](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/232fd8eca38b09c80713903bd38338c589325a74) | 105/105 | 5 | [ARQUITETURA-D18.docx](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/232fd8eca38b09c80713903bd38338c589325a74/documentos/ARQUITETURA-D18.docx) (2 páginas, 1 desenhos) |

**369/369 testes locais (353 regressões + 16 novos); três verificações D0.** 11 dos 16 novos falharam na D17. Sete páginas Word, quatro desenhos incorporados; fontes DOT/Mermaid e conferência visual.

- ÍMPETO: reduzir match, esgotamento ou bloqueio por prova já persistida antes de cancelar missão ociosa, sem abrir novas ondas. Proprietário deve liberar ou ter encerramento explicitamente confirmado e lease expirada. Snapshot SQLite por missão; não há snapshot entre bancos. Ocultar deferimento antigo em missão terminal sem reembolsar reserva.
- EXEGESE: INSERT OR IGNORE e leitura do vencedor na mesma transação de ensino confirmado; recusa conflito, preserva primeira prova se instrução idêntica.
- Executor: lookup None somente na ausência da chave e de recibo da tarefa; identidade divergente ou duplicada é invalid. Replay ambíguo recusado; múltiplos recibos válidos de predecessor não habilitam dependente.
- Ensaio: encerramento abrupto de subprocesso real após commit de match, confirmação de encerramento, relógio simulado para expirar lease, redução sem novo despacho. Duas conexões WAL demonstraram snapshot consistente; trigger e duplicidade injetada em testes negativos.

**Limites:** schemas, provas D15, lógica D16, telas D14 e artefatos D14–D17 intactos. Sem migração, reparo de registros históricos, nova capacidade, API, tela ou homologação Windows/BIM/CAIN. Branches candidatas, sem merge. Main da documentação recebeu alterações independentes de MOTRIZ/MRC, não conflitantes com a tríade e não alteradas por D18.

**Prioridade seguinte:** revisar coerência de recibos e evidência entre operação, aprendizagem e decisão temporal sem ampliar o escopo.

## D19 — coerência de prova entre execução, aprendizagem e decisão

29/12/2026. Candidato 0.1.0-d19.candidate.1. Baseline D18 preservada. Correção de lógica existente.

| Programa | Commit candidato | Testes | Novos | Word |
|---|---|---:|---:|---|
| ÍMPETO | [fdb77758f5c4](https://github.com/douglascorreacavasso/-MPETO/commit/fdb77758f5c412454f302eeea315a6a7b658f433) | 177/177 | 5 | [ARQUITETURA-D19.docx](https://github.com/douglascorreacavasso/-MPETO/blob/fdb77758f5c412454f302eeea315a6a7b658f433/documentos/ARQUITETURA-D19.docx) (2 páginas, 1 desenho) |
| EXEGESE | [a40d51c3a18a](https://github.com/douglascorreacavasso/EXEGESE/commit/a40d51c3a18afa3fe8ea15f7e0fa0b25b44c5dbc) | 96/96 | 4 | [ARQUITETURA-D19.docx](https://github.com/douglascorreacavasso/EXEGESE/blob/a40d51c3a18afa3fe8ea15f7e0fa0b25b44c5dbc/documentos/ARQUITETURA-D19.docx) (2 páginas, 1 desenho) |
| Executor Universal | [f3d25c05d39d](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/f3d25c05d39da1807d9c8d9e39bd32a31927b388) | 111/111 | 6 | [ARQUITETURA-D19.docx](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/f3d25c05d39da1807d9c8d9e39bd32a31927b388/documentos/ARQUITETURA-D19.docx) (2 páginas, 1 desenho) |

**384/384 testes locais (369 regressões + 15 novos); três verificações D0.** 12 dos 15 novos falharam na D18. Seis páginas Word, três desenhos incorporados e fontes DOT/Mermaid; conferência visual.

- Validador compartilhado proof.py D15/D19: cronologia declarada started_at ≤ ended_at, com fuso e fração decimal integral; recibo sem prova no piloto não pode carregar hash, checks ou efeito verificado. Schema e goal_logic D16 mantidos; SHA-256 da nova prova comum: 678f1b0887bc8ffef3bafbb1cc830007fb5f75e5fdcfb4f2a5da8c88963589f3.
- ÍMPETO: validar prova no IPC e na classificação do resultado. Recibo incoerente é uncertain sem prova aceita, dependentes não liberadas. Falha conhecida coerente permanece failed. Prazo da missão ainda é controlado localmente, não pelo horário alegado do recibo.
- EXEGESE: validação comum no ensino, referência e fingerprint; não aprende de cronologia contraditória nem confunde correlação com identidade física. Contexto, critérios e aprovação anteriores preservados.
- Executor: recusa persistir novo recibo cronologicamente invertido; lookup/replay/predecessor não aceitam recibo incoerente. A telemetria exige prova positiva integral ou falha conhecida sem prova; não contabiliza incerteza como falha.
- Casos novos com observações locais reais, recibos sintéticos/modificados, clock civil simulado, fusos e fração submicrossegundo. Regressão inclui subprocessos reais D18.

**Limites:** sem migração/reabertura de registros terminais ou correção automática do histórico; cronologia interna não autentica relógio, não garante sincronização, prazo físico ou ausência de efeito. Sem nova tela, API, efeito ou capacidade, sem homologação Windows/BIM/CAIN. Branches candidatas verificadas; sem merge.

**Prioridade seguinte:** fechar pendências de consistência e preparar matriz de homologação dos perfis já projetados, em vez de ampliar o escopo.


## D20 — validação integrada e matriz de homologação

29/12/2026. Candidato 0.1.0-d20.candidate.1, baseline D19 preservada. Correção de lógica existente, sem ampliar capacidades.

| Programa | Commit candidato | Testes | Novos | Word |
|---|---|---:|---:|---|
| ÍMPETO | [3b588bc365d7](https://github.com/douglascorreacavasso/-MPETO/commit/3b588bc365d73b1254f1e6e56470cc48248e8a1a) | 182/182 | 5 | [ARQUITETURA-D20.docx](https://github.com/douglascorreacavasso/-MPETO/blob/3b588bc365d73b1254f1e6e56470cc48248e8a1a/documentos/ARQUITETURA-D20.docx) (2 páginas, 1 desenho) |
| EXEGESE | [fae72b727fb8](https://github.com/douglascorreacavasso/EXEGESE/commit/fae72b727fb857876af585a8d6aa5c07ab242a66) | 99/99 | 3 | [ARQUITETURA-D20.docx](https://github.com/douglascorreacavasso/EXEGESE/blob/fae72b727fb857876af585a8d6aa5c07ab242a66/documentos/ARQUITETURA-D20.docx) (2 páginas, 1 desenho) |
| Executor Universal | [ad48eaab67f7](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/ad48eaab67f7fcfd4901749b0996ea1778f4c293) | 116/116 | 5 | [ARQUITETURA-D20.docx](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/ad48eaab67f7fcfd4901749b0996ea1778f4c293/documentos/ARQUITETURA-D20.docx) (2 páginas, 1 desenho) |

**397/397 testes locais (384 anteriores + 13 novos), três verificações D0.** Dez dos treze novos casos não passavam na D19. Seis páginas Word, três fluxogramas incorporados, fontes DOT/Mermaid e revisão visual. Schemas, proof.py, goal_logic.py, testes/maquetes anteriores e bases independentes preservados.

- ÍMPETO: validar prévia contra o plano local (capacidade, inputs, condições, verificador, versão, timeout, escopo e dependências); proposta não concede autoridade.
- EXEGESE e Executor: erro de validação de schema responde invalid em vez de unavailable. Recusa de política e indisponibilidade conservam significado anterior.
- Executor strict_static: predecessor exige prova coerente com capacidade, entradas e critério da política local; rejeitar prova re-hasheada que viola caminho, tamanho ou limite físico do literal. Perfil legado mantém validação conservadora. Não constitui defesa contra adulteração arbitrária do banco.
- Ensaio real com workers separados: 9 critérios estáticos, 7 capacidades de leitura, aprovação, 3 ticks até pausa e reabertura SQLite, 6 ticks até conclusão, 9 traduções/recibos/journal; retomada não repete trabalho e arquivo permanece intacto. Serviço D12 por relógio: finished, 1 poll, completed, 1 passo reservado.

| Perfil | Estado comprovado |
|---|---|
| Linux/POSIX read-only | Laboratório local integrado, sem instalação de daemon |
| Windows nativo / macOS | Não homologado; sonda Windows recusada em Linux (exit 2, executed=false, homologated=false) |
| BIM / CAIN / Gerente reais | Integrações não homologadas |
| Telas D14 | Quatro áreas por programa mapeadas à lógica existente, maquetes estáticas, GUI não implementada |
| Sandbox | API separada, não disponível como operação RPC |

Sem nova capacidade, efeitos, schemas, telas, migração ou modificação de históricos terminais. Branches candidatas, sem merge. Próximo gate: ensaio Windows nativo quando houver ambiente autorizado; sondas não equivalem a homologar o Executor.


## D21 — perfil Windows candidato (29/12/2026)

**Revisão 0.1.0-d21.candidate.1.**

| Programa | Commit fixado | Testes | Novos | Word |
|---|---|---:|---:|---|
| ÍMPETO | [6ab9f16](https://github.com/douglascorreacavasso/-MPETO/commit/6ab9f16e61e1dbc7c9be8a8487494eebd8ede9a4) | 183/183 | 1 | [ARQUITETURA-D21.docx](https://github.com/douglascorreacavasso/-MPETO/blob/6ab9f16e61e1dbc7c9be8a8487494eebd8ede9a4/documentos/ARQUITETURA-D21.docx) (2 páginas, 1 desenho) |
| EXEGESE | [49231e8](https://github.com/douglascorreacavasso/EXEGESE/commit/49231e8f723c7f94d8e74f68b6fac600c7d00434) | 101/101 | 2 | [ARQUITETURA-D21.docx](https://github.com/douglascorreacavasso/EXEGESE/blob/49231e8f723c7f94d8e74f68b6fac600c7d00434/documentos/ARQUITETURA-D21.docx) (2 páginas, 1 desenho) |
| Executor Universal | [f3e3295](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/f3e32957fd84d12eece4b5bf226f49f2b0311555) | 128/128 | 12 | [ARQUITETURA-D21.docx](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/f3e32957fd84d12eece4b5bf226f49f2b0311555/documentos/ARQUITETURA-D21.docx) (2 páginas, 1 desenho) |

**412/412 testes locais (397 anteriores + 15 novos), três verificações D0.** Seis páginas Word com três desenhos incorporados, fontes DOT/Mermaid e revisão visual. Contratos 1.0.0, verificadores comuns, provas, histórico, maquetes estáticas e comportamento POSIX preservados.

- Executor: adaptador Windows candidato integrado ao núcleo de recibos, idempotência, dependências, escopo e orçamento; selecionado explicitamente em configuração local. Raiz fixa NTFS e identidade de volume/arquivo; leitura estática por handles, duas observações coerentes, sem fallback para POSIX. Seis capacidades existentes (SHA-256, tamanho, ocorrências, linhas, palavras, estatísticas) e oito critérios; sem listagem, busca dinâmica, escrita, shell, rede ou aprendizagem Windows. Banco candidato tem vínculo independente; o histórico POSIX permanece inalterado.
- EXEGESE: catálogo reduzido é interpretado com a mesma gramática e verificadores; capacidade indisponível não se torna proposta executável. Núcleo inalterado.
- ÍMPETO: indisponibilidade do worker escolhido no Linux conserva despacho recuperável e dependente pendente; nenhuma troca automática de ambiente. Núcleo inalterado.
- Ensaio `python exemplos/windows_d21_lab.py --allow-native`: script de fixtures temporárias com RPC, oito critérios e seis capacidades planejadas, prova, replay/lookup, recusa de caminho fora da concessão, hardlink e raiz divergente. Neste host Linux o script recusou execução com exit 2, executed=false, homologated=false. Os testes com doubles da API não provam execução Win32.
- CI: [workflow candidato de teste Windows](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/f3e32957fd84d12eece4b5bf226f49f2b0311555/.github/workflows/windows-d21.yml) publicado na branch candidata, runner Windows, permissões somente leitura, timeout de 8 minutos. Ensaio nativo aprovado (evidência abaixo); não é homologação de produção.

**Pendente:** repetir integração completa da tríade no Windows autorizado, incluindo a revisão de diferenças com o Windows do usuário. macOS, BIM/CAIN/Gerente reais, GUI funcional, aprendizagem Windows e efeitos de escrita não homologados. Sem instalação, merge, migração ou nova capacidade.


**Resultado nativo confirmado:** [CI 52572130049](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52572130049), Windows real, Python 3.12, commit `a85e14c82a462f5e814e0ca5f634722b221cd4f3`. Log: executed=true, criteria=8, capabilities=6, receipts=8, hardlink_refused=true, replay_unchanged=true, root_mismatch_denied=true, homologated=false. [Primeiro ensaio](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52571641639) recusou caminho final divergente da pasta temporária; [segundo](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52571930105) falhou na limpeza por conexão SQLite aberta. Corrigidos somente os preparativos (resolução do caminho físico) e encerramento da bancada (fechamento explícito SQLite); regras do Executor intocadas. 128/128 testes locais do Executor reexecutados com sucesso. Três documentos Word atualizados e novamente renderizados, seis páginas. O commit documental posterior não alterou código testado.


## D22 — integração nativa e recuperação após interrupção (29/12/2026)

**Revisão 0.1.0-d22.candidate.1.**

| Programa | Commit documental fixado | Testes locais | Novos | Word |
|---|---|---:|---:|---|
| ÍMPETO | [17ad6e0](https://github.com/douglascorreacavasso/-MPETO/commit/17ad6e007035ccba6a49685d913c17eefada20fd) | 187/187 | 4 | [ARQUITETURA-D22.docx](https://github.com/douglascorreacavasso/-MPETO/blob/17ad6e007035ccba6a49685d913c17eefada20fd/documentos/ARQUITETURA-D22.docx) (2 páginas, 1 desenho) |
| EXEGESE | [3e673ae](https://github.com/douglascorreacavasso/EXEGESE/commit/3e673aeb1e44ba7d2188605eb0655da645235c5c) | 101/101 | 0 | [ARQUITETURA-D22.docx](https://github.com/douglascorreacavasso/EXEGESE/blob/3e673aeb1e44ba7d2188605eb0655da645235c5c/documentos/ARQUITETURA-D22.docx) (2 páginas, 1 desenho) |
| Executor Universal | [72f6e0a](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/72f6e0a68236e285b4d52f2b8eacba8b4c224cdb) | 128/128 | 0 | [ARQUITETURA-D22.docx](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/72f6e0a68236e285b4d52f2b8eacba8b4c224cdb/documentos/ARQUITETURA-D22.docx) (2 páginas, 1 desenho) |

**416/416 testes locais (412 D21 + quatro novos), três verificações D0 de formato. Seis páginas Word, três fluxogramas incorporados, fontes DOT/Mermaid, revisão visual.** Nenhum arquivo de núcleo, schema, prova comum, lógica de critérios, maquete ou teste anterior modificado. O código novo é somente a bancada D22, quatro testes e workflow isolado de Windows.

### Comprovação integrada

[CI Windows nativa aprovada](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52577969251), job 162687093764, Python 3.12. Commit de código ÍMPETO `15d9af7423dbf49cb8c5b4335a05e2cb2e56c043`, EXEGESE `49231e8f723c7f94d8e74f68b6fac600c7d00434`, Executor `f3e32957fd84d12eece4b5bf226f49f2b0311555`, fixados no workflow; os commits documentais posteriores preservam esse código. Ensaio POSIX local também aprovado, com o mesmo roteiro e seleção explícita sem fallback. [Evidência Windows JSON](https://github.com/douglascorreacavasso/-MPETO/blob/17ad6e007035ccba6a49685d913c17eefada20fd/documentos/evidencias/D22-windows.json); [evidência POSIX JSON](https://github.com/douglascorreacavasso/-MPETO/blob/17ad6e007035ccba6a49685d913c17eefada20fd/documentos/evidencias/D22-posix.json).

| Fase | Estado observado nos dois ambientes |
|---|---|
| Gate | Diagnóstico, prévia automática e DAG em cadeia de oito tarefas; nenhuma tradução persistida nem recibo antes da autorização. |
| Ticks 1–2 | Duas tarefas succeeded; pausa e saída do coordenador. |
| Tick 3 | Worker real confirma recibo da tarefa 3; coordenador sai abruptamente com exit 73 antes de registrar a prova; estado dispatching, cinco dependentes pending, reserva inflight. |
| Recuperação | Confirmar processo parado; tentativa precoce recusada; aguardar lease real de 60 s; reserva 3 abandonada sem reembolso. |
| Tick 4 | Injetar indisponibilidade de lookup; manter despacho/tentativa e não traduzir ou executar o comando novamente. Reserva deferred. |
| Ticks 5–10 | Lookup real recupera exatamente o recibo já existente; executar apenas tarefas 4–8; carteira completed, ativação closed, uma tentativa por tarefa. |

Em cada ambiente: 8 critérios, 6 capacidades (SHA-256, tamanho, ocorrências, linhas, palavras, estatísticas), 8 traduções, 8 recibos, 8 registros de journal, 10 ticks, 8 reservas settled, 1 abandoned, 1 deferred. Nenhuma reexecução, nenhuma alteração nas linhas anteriores, arquivos da fixture intactos. Sem listagem, busca dinâmica, escrita, shell, rede operacional ou novo efeito. Queda real do processo; indisponibilidade de lookup é injeção deliberada, e não falha real do worker. A bancada não prova tolerância a falta de energia ou corrupção SQLite.

**Pendente:** homologação de produção, ensaio no PC do usuário, macOS, integração BIM/CAIN/Gerente e GUI funcional. Próximo gate D23: conectar a supervisão de eventos/ativação já existente à tríade no Windows; verificar pausa, revogação e cancelamento com recibos e reservas preservados, sem adicionar capacidades. Sem instalação, merge ou migração.


## D23 — proatividade por eventos e supervisão — 29/12/2026

| Projeto | Commit fixado | Testes locais | Novos | Word |
|---|---|---:|---:|---|
| ÍMPETO | [403dd5b](https://github.com/douglascorreacavasso/-MPETO/commit/403dd5b6552699b6e3deceb7ce5940fe4aff8bb9) | 194/194 | 7 | [ARQUITETURA-D23.docx](https://github.com/douglascorreacavasso/-MPETO/blob/403dd5b6552699b6e3deceb7ce5940fe4aff8bb9/documentos/ARQUITETURA-D23.docx) (2 páginas, 1 desenho) |
| EXEGESE | [f397b63](https://github.com/douglascorreacavasso/EXEGESE/commit/f397b63075e6aaba5d7c4d484ac304aecd6ed24e) | 101/101 | 0 | [ARQUITETURA-D23.docx](https://github.com/douglascorreacavasso/EXEGESE/blob/f397b63075e6aaba5d7c4d484ac304aecd6ed24e/documentos/ARQUITETURA-D23.docx) (2 páginas, 1 desenho) |
| Executor Universal | [be8ccf7](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/be8ccf77192a2e02e9e32fdf56436224bfb3e551) | 128/128 | 0 | [ARQUITETURA-D23.docx](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/be8ccf77192a2e02e9e32fdf56436224bfb3e551/documentos/ARQUITETURA-D23.docx) (2 páginas, 1 desenho) |

**423/423 testes locais, sete novos no ÍMPETO; três verificações D0.** Quatro falhas reproduzidas em D22 antes da correção: ativação ociosa após revogação, evento running após resolução de reserva revogada, admissões extras sob regra revogada em um chunk e evento aberto após cancelamento. Alterações no núcleo somente em `events.py`, `budget.py`, `local_service.py`. Núcleos de EXEGESE e Executor, contratos, schemas e recibos preservados. Seis páginas Word, três fluxogramas incorporados e fontes DOT/Mermaid; renderização e revisão visual concluídas.

### Evidência da tríade

[CI nativa Windows D23 aprovada](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52585636131), job 162713664722, commit testado ÍMPETO `125b83147719b3c83f4ce85ad28a641c7c263bf9`, pares D22 fixados `3e673aeb1e44ba7d2188605eb0655da645235c5c` e `72f6e0a68236e285b4d52f2b8eacba8b4c224cdb`. POSIX local aprovado. [Regressão D22 Windows aprovada](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52585635905), oito recibos, dez ticks e recuperação por lookup sem reexecução. [Windows JSON](https://github.com/douglascorreacavasso/-MPETO/blob/403dd5b6552699b6e3deceb7ce5940fe4aff8bb9/documentos/evidencias/D23-windows.json), [POSIX JSON](https://github.com/douglascorreacavasso/-MPETO/blob/403dd5b6552699b6e3deceb7ce5940fe4aff8bb9/documentos/evidencias/D23-posix.json).

| Cenário | Resultado em ambos os ambientes |
|---|---|
| Sinal autorizado e pausa/retomada | Duplicata descartada, fonte/tipo/cota inválidos recusados; painel para após primeiro recibo, CAS protege revisão; reabrir serviço e retomar mesma ativação. 8 recibos e 8 reservas; evento terminal em fila encerrado. |
| Relógio | Disparo único no momento autorizado, 3 recibos e 3 reservas. |
| Revogação | Preserva o quantum já admitido e bloqueia novas reservas; dois eventos revogados. Nova regra explícita conclui 2 tarefas restantes, 3 recibos ao total. |
| Cancelamento | Um recibo comprovado preservado e 2 tarefas pendentes canceladas; evento e ativação encerrados sem despacho adicional. |

Por ambiente: 17 critérios autorizados; 15 traduções, recibos e reservas, 17 registros de journal, duas tarefas canceladas, arquivos intactos, nenhuma reexecução. Revogação não equivale a interrupção imediata nem cancela a missão. Reserva pendente/proprietário impedem fechamento automático; sem reembolso. Origem de sinal é rótulo local autorizado, não autenticação de rede. Escopo de ensaio somente leitura, não homologado.

**Próximo gate D24:** transformar as maquetes D14 em painéis operacionais mínimos ligados ao estado e os controles existentes: supervisão de ÍMPETO, interpretação de EXEGESE e recibos do Executor, sem ampliar capacidades. Pendente validação no PC do usuário, macOS, BIM/CAIN/Gerente e homologação de produção. Sem instalação, migração ou merge.


## D24 — painéis desktop operacionais ligados aos motores — 29/12/2026

| Projeto | Commit fixado | Testes locais | Novos | Word |
|---|---|---:|---:|---|
| ÍMPETO | [09383b1](https://github.com/douglascorreacavasso/-MPETO/commit/09383b1c387c465ff162619a10f48795939937de) | 198/198 | 4 | [ARQUITETURA-D24.docx](https://github.com/douglascorreacavasso/-MPETO/blob/09383b1c387c465ff162619a10f48795939937de/documentos/ARQUITETURA-D24.docx) (2 páginas, 2 desenhos) |
| EXEGESE | [094426c](https://github.com/douglascorreacavasso/EXEGESE/commit/094426ca3655367cee72494a88065dcf016b0f2d) | 105/105 | 4 | [ARQUITETURA-D24.docx](https://github.com/douglascorreacavasso/EXEGESE/blob/094426ca3655367cee72494a88065dcf016b0f2d/documentos/ARQUITETURA-D24.docx) (2 páginas, 2 desenhos) |
| Executor Universal | [54c5ef9](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/commit/54c5ef9072feaf7e4761273f2b8783a7662939cb) | 132/132 | 4 | [ARQUITETURA-D24.docx](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/54c5ef9072feaf7e4761273f2b8783a7662939cb/documentos/ARQUITETURA-D24.docx) (2 páginas, 2 desenhos) |

**435/435 testes locais (423 anteriores + 12 novos), três verificações D0.** Três módulos desktop independentes, com Tkinter/ttk e componentes de apresentação locais; três abas por projeto, nove no total. Workers anteriores, schemas e provas comuns preservados. Somente núcleo Executor e adaptador Windows recebem parâmetro opt-in de consulta read-only, sem mudança de comportamento padrão. Seis páginas Word, seis desenhos incorporados, fontes DOT/Mermaid e renderização conferida.

| Projeto | Áreas ligadas ao motor | Limite |
|---|---|---|
| ÍMPETO | Central de missão (fila, estado, eventos, polls e reserva, pausa CAS), Mesa lógica (tarefas/tentativas e supervisão), Provas e controles (recibos e auditoria). | Somente pausa cooperativa com confirmação e revisão exibida; leitura por banco, não snapshot distribuído. Início, retomada, cancelamento, revogação e recuperação no host. |
| EXEGESE | Mesa de interpretação (prévia tipada/cópia), Comandos e referências (catálogo declarado filtrado e diagnóstico), Histórico (traduções persistidas do digest/escopo configurado). | Prévia sem persistir, sem aliases aprendidos, sem despachar, ensinar ou resolver referências automaticamente. |
| Executor Universal | Ambiente e capacidades (perfil/catalog), Execuções e comando (JSON emitido/lookup), Recibos e recuperação (resultado e prova). | Adaptador explícito, binding existente, SQLite mode=ro; execute recusado. Perfil learning_db e sandbox/rollback fora do console. |

### Evidência integrada

[CI Windows D24 aprovada](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596980031), job 162752759977. Commits de código fixados: ÍMPETO `5678a8bb0504fdda1692e02977bdb0f49094c900`; EXEGESE `d856f22925ef8181c1c34f1fe995cf0f5c41fbc6`; Executor Universal `48029f07d9440ed2e5b003162fe70581291bb62a`. [D23 Windows aprovada](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596979792) (15 recibos, quatro cenários) e [D22 Windows aprovada](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596979886) (oito recibos, dez ticks, recuperação por lookup). [JSON Windows](https://github.com/douglascorreacavasso/-MPETO/blob/09383b1c387c465ff162619a10f48795939937de/documentos/evidencias/D24-windows.json), [JSON POSIX](https://github.com/douglascorreacavasso/-MPETO/blob/09383b1c387c465ff162619a10f48795939937de/documentos/evidencias/D24-posix.json).

- POSIX: modelos de apresentação e workers reais, 3 critérios, 3 traduções, 3 recibos, 3 reservas, sem reexecução. Sem display local; nenhum teste de widgets reivindicado no POSIX.
- Windows real: nove abas exercitadas, controles mapeados e callbacks sem erro; prévia não grava, catálogo e lookup sem reexecução; confirmação negativa não pausa; revisão obsoleta recusada; pausa gráfica após primeiro recibo, host retoma e conclui as três tarefas; painel terminal bloqueia nova pausa. Comando alterado/inválido limpa recibo anterior; histórico isolado; arquivos intactos.
- Não houve screenshot real, inspeção visual de pixels, homologação de acessibilidade ou teste no PC do usuário. Mapas e fluxos no Word são desenhos lógicos, não capturas de execução. Os controles que não constam da matriz D24 permanecem no host ou em planejamento D14.

**Próximo gate D25:** testar ligação de configuração e ciclo de vida com host BIM/Gerente, via fábrica confiável e autorizações existentes, sem criar novos motores ou capacidades. Integração CAIN, macOS, instalação e homologação pendentes. Sem migração ou merge.

## 0.1.0-d25.candidate.1 — 29/12/2026

**Entrega do Gerente à tríade, validada em bancada.** Host localizado no BIM---o-Jarvis, [bim_gerente.py fixado](https://github.com/douglascorreacavasso/BIM---o-Jarvis/blob/4f1a9ecf01880a7489296923299df8bf523bdda8/PROGRAMA/bat/bim_gerente.py), blob 3ae2cbade7b3e74c9d047f85ba5614b1576fb03f. A função real `montar_pedido` e a serialização Markdown foram usadas com modelo, normalização e descoberta de projeto isolados. Fila do Triângulo intacta, sem voz, instalação nem Ollama. `GerenteHandoff.review/submit/observe` usa missão explícita única pré-aprovada de leitura, regra de sinal com quota 1, correspondência de revisão, orçamento e journals, confirmação explícita e deduplicação. A fonte e o digest não autenticam host remoto; sem schema, rede, efeito ou capacidade nova. EXEGESE e Executor preservados.

- 442/442 testes locais: ÍMPETO 205 (sete novos), EXEGESE 105, Executor 132. POSIX e [Windows D25](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52609693908) (job 162796436798): três traduções, três recibos, três reservas, pausa após o primeiro, mesma ativação retomada, sem reexecução nem alteração de arquivos. Aprovação negativa, revisão alterada, duplicação e revogação exercitadas. [D22 Windows](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52609693867) aprovou. [D23 Windows](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52609693879) falhou na primeira tentativa em revoke_during_tick (estados inesperados), passou na segunda (job 162798028378, 15 recibos); causa não isolada, ocorrência intermitente a investigar antes de homologação.
- Código testado: ÍMPETO `925e56743ee5f111d5601b67322ca5e4f37d0c58`; EXEGESE `094426ca3655367cee72494a88065dcf016b0f2d`; Executor `54c5ef9072feaf7e4761273f2b8783a7662939cb`.
- Documentos Word, seis páginas e seis diagramas (renderizados e conferidos): [ÍMPETO Word](https://github.com/douglascorreacavasso/-MPETO/blob/7c6bfa56b9fb40785353e09cc29ba99f992c68ea/documentos/ARQUITETURA-D25.docx) · [EXEGESE Word](https://github.com/douglascorreacavasso/EXEGESE/blob/5d1489bfecd0cce462cc25662de971194d08bbee/documentos/ARQUITETURA-D25.docx) · [Executor Universal Word](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/blob/2dd3ddf7a239d3dab62a7f2ad6c416fa671e4fbd/documentos/ARQUITETURA-D25.docx). [POSIX](https://github.com/douglascorreacavasso/-MPETO/blob/7c6bfa56b9fb40785353e09cc29ba99f992c68ea/documentos/evidencias/D25-posix.json) e [Windows](https://github.com/douglascorreacavasso/-MPETO/blob/7c6bfa56b9fb40785353e09cc29ba99f992c68ea/documentos/evidencias/D25-windows.json). Nove abas D24 preservadas.

**Próximo gate D26:** ligar a confirmação real do BIM ao adaptador em candidato do host e testar configuração, mapeamento explícito de missão, autorização e devolução do estado; investigar intermitência D23. CAIN após validar a ligação. macOS, instalação, homologação e merge pendentes.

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
