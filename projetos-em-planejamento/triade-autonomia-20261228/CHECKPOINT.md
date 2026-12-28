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
