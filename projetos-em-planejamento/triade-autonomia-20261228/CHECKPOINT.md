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
