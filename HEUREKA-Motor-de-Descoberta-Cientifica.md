# HEUREKA — Motor de Descoberta Científica

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV65%20-%20HEUREKA/INV65-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20HEUREKA.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV65 - HEUREKA](imagens-dos-programas/INV65%20-%20HEUREKA/LEIA-ME.md) · 0 imagens.

Autor: Douglas Corrêa Cavasso. Revisão 17/12/2026. Fundação alpha, não homologada.
## Missão
Transformar observações em hipóteses concorrentes, protocolos, experimentos, refutações e evidências reproduzíveis. Ajuste de equação não comprova causalidade, novidade ou validade universal.
## Arquitetura
Desktop local → coordenador → dados imutáveis e hash → protocolo pré-registrado → divisão treino/teste → workers isolados → adaptadores → avaliação → refutação → reprodução → SQLite → exportação JSON/RO-Crate. Sem execução de código arbitrário ou acesso a instrumentos/rede por padrão. Limites de recursos: dois workers inicialmente, expansão condicionada à medição.
## Bancadas (24)
Central, Observatório, Dados, Hipóteses, Matemática, Causalidade, Temporal, Experimentos, Física, Contrafactuais, Estatística, Refutação, Reprodução, Anomalias, Generalização, Vida Artificial, Inteligência, Biblioteca Científica, Biblioteca de Falhas, Grafo, Integrações, Metacognição, Aula, Relatórios.
## Motores previstos (28)
Observação, anomalias, curiosidade, perguntas, hipóteses, matemática, causalidade, temporal, dinâmica, desenho experimental, simulação, otimização, contrafactual, refutação, contraexemplos, estatística, incerteza, reprodução, generalização, literatura, novidade, memória, metacognição, transferência, aprendizagem, auditoria, segurança, coordenação.
## Fusão tecnológica
Orange/Orange Canvas: referência visual funcional, sem copiar código GPL antes da revisão de licença. Tetrad (CMU), jamovi, OpenMOLE e OpenModelica: referências de bancadas; integração por adaptadores quando viável. PySR/SymbolicRegression.jl para regressão simbólica; PySINDy para dinâmica; DoWhy, causal-learn, Tigramite, DAGitty e pcalg para causalidade; BoTorch, Optuna, SALib, Ax para experimentos; SciPy, statsmodels, PyMC, SymPy, Pint para estatística e matemática; Z3, Lean e Hypothesis para contraexemplos; DuckDB, SQLite, MLflow para dados e proveniência; FMPy para FMI; Mesa para agentes. AI Scientist como referência de automação, sem habilitar execução livre. Fontes: https://orangedatamining.com/ ; https://pysr.ai/ ; https://www.pywhy.org/dowhy/ ; https://openmole.org/ ; https://openmodelica.org/ ; https://www.jamovi.org/ ; https://www.dagitty.net/ ; https://cran.r-project.org/ ; https://www.nist.gov/ ; https://openalex.org/ ; https://www.researchobject.org/ro-crate/ ; https://osf.io/ . Candidatos adicionais constam no README. Auditoria de versões/licenças e integração executável pendentes.
## Fronteiras
Fábrica de Fórmulas: geração/avaliação de expressões e unidades; Metacognição: revisão metodológica e memória; MRC: padrões; CAIN/BIM: experiências e agentes; Mesa3D: simulações; Bolsa: análise histórica sem ordens. Adaptadores versionados, sem alterar bancos alheios. MNEMOS recebe evidências somente por contrato autorizado.
## Identidade
Obsidiana #080E19, painel #101E30, ciano #36DDF4, ouro #FFD166, violeta #9F7AEA, verde #42E5A4, coral #FF647C. Prisma hexagonal, órbitas e núcleo dourado. Protótipo local anterior V0.2 possui 24 telas; seus arquivos não foram incorporados nesta branch nesta rodada.
## Fluxograma
```mermaid
flowchart TD
 A[Observação] --> B[Hipóteses concorrentes]
 B --> C[Protocolo e divisão de dados]
 C --> D[Experimentos]
 D --> E[Avaliação e refutação]
 E --> F{Resultado}
 F -->|Inconclusivo ou refutado| B
 F -->|Evidência favorável| G[Reprodução]
 G --> H[Auditoria e memória]
 H --> A
```
## Estados científicos
Observado, hipótese, planejado, executado, refutado/inconclusivo/favorável, reproduzido internamente, reproduzido independentemente, generalizado, validado externamente. Nunca atribuir validação externa automaticamente.
## Homologação
Testar verdade conhecida, ruído, confundimento, efeito nulo, dados inválidos, temporalidade, extrapolação, múltiplas comparações, reprodutibilidade, falha de worker, persistência, integração, instalação/atualização/rollback. Protocolo Universal e PTSA em DOCUMENTA-O-BASE. Fonte publicada em branch candidata não equivale a release. Index raiz informativo, instalador único Windows a preparar, dados separados, ícone consistente.
## Entrega atual
Núcleo Python inicial para comparar previsões em dados reservados, registrar evidências SQLite e exportar JSON; testes unitários fornecidos, execução ainda não comprovada no GitHub. Integrações PySR/DoWhy, UI desktop, instalador, homologação e revisão de licenças pendentes. Não substituir o protótipo visual local.

## Fonte
https://github.com/douglascorreacavasso/HEUREKA-Motor-de-Descoberta-Cient-fica/pull/1
Ficha aditiva, numeração a consolidar. Word mestre pendente.


## Atualização 20/12/2026 — Rodadas 04 a 07
**Versão candidata 0.7.0-alpha.1**, código publicado apenas em dev/heureka-alpha: https://github.com/douglascorreacavasso/HEUREKA-Motor-de-Descoberta-Cient-fica/commit/0286d3d00113ecb0ce911fac91de44818122dff0 . Preservadas a branch main e a identidade V0.2 recuperada.
- PySR 2.7.3 / Julia 1.13.5, PySINDy 2.1.0 e DoWhy 0.14 executados diretamente; testes sintéticos aprovados. Motor efetivo, versão, fallback e limitações registrados.
- 24/24 bancadas vinculadas a operações iniciais do backend; 24/24 operações GUI aprovadas em Chromium, exportação JSON e SQLite. Não equivale à conclusão de todos os 28 motores.
- Testes locais finais: 40/40, sem skips. Benchmark real de manchas solares 1700–2008, 78 pontos de teste: RMSE 22,847 contra 31,782 de persistência (um passo), não prova causalidade. Testes de ruído, efeito nulo, confundimento e 100.000 pontos realizados.
- Linux x64 compilado e autocheck aprovado. Backup e restauração em cópia nova com SHA-256 idêntico. Workflow Windows EXE Inno Setup preparado; runner R05 falhou por WinError 32 de SQLite, causa corrigida com fechamento explícito; confirmação Windows da revisão pendente.
- Protocolo Universal/PTSA: **não homologado**. Ainda pendem instalador Windows efetivamente validado e publicado, atualizador automático, empacotamento dos três motores externos, auditoria independente, contratos com programas vizinhos, revisão de licenças, Word mestre, validação macOS e critérios restantes. Registros técnicos e logs na branch de desenvolvimento, docs/RODADA-04.md até docs/RODADA-07.md. A publicação do código candidato não autoriza release definitiva.

### Confirmação posterior do CI — 20/12/2026
A correção Windows foi confirmada no Core do run 50649713549. Windows e Linux: workflow de pacote 50649713659 aprovado integralmente; Inno Setup compilou EXE, executou instalado, reinstalou e desinstalou preservando banco. Artefato Windows baixado e SHA-256 do EXE conferido: 3be22405061901d50843bdf6df6897350f18c656e47e3b74f54ef4ba4c11eebb; 17.520.551 bytes. Link: https://github.com/douglascorreacavasso/HEUREKA-Motor-de-Descoberta-Cient-fica/actions/runs/50649713659 . Manifesto candidato em commit 09e72fb59a839fcff2c8b7d6ce3578616ba523ce. Continua **candidata offline**, sem release definitiva: dependências nativas não estão empacotadas, atualização automática e validação independente pendentes.

## Atualização 21/12/2026 — R08/R09
Candidatas 0.8.0-alpha.1 e 0.8.0-alpha.2 publicadas na branch de desenvolvimento, preservando main e V0.7 aprovada.
- R08: runtime CPython privado Windows com dependências científicas fixadas, protocolo JSON isolado, fallback identificado, preparação explícita Julia e testes de timeout/falha. Preparação de atualização com instalador verificado e snapshot SQLite; CI migração e rollback da V0.7 configurada.
- Código R08: https://github.com/douglascorreacavasso/HEUREKA-Motor-de-Descoberta-Cient-fica/commit/9de1c128785c714818ffffac7074e1eb965c4798; regressão Core Windows/Linux e Science aprovada no run 50719160502. Pacote Linux aprovado; instalador Windows em validação no run 50719160545.
- R09: priorização auditável de perguntas, otimização quadrática em domínio observado, bootstrap IID para incerteza, contraexemplos reservados; intercâmbio JSON por SHA-256, origem autodeclarada, sem execução de código nem certificação de programas externos. 57/57 testes locais aprovados, incluindo PySR 2.7.3 (RMSE 0), PySINDy 2.1.0 (RMSE 5,49e-6), DoWhy 0.14 (efeito 3,0403 vs 3). Código: https://github.com/douglascorreacavasso/HEUREKA-Motor-de-Descoberta-Cient-fica/commit/c67c6562058331f128bc68cd5b80141cd94b7358. CI 50719703695, 50719703696 e validação visual 50719703823 iniciadas.
- Continuam pendentes a confirmação de instalação nativa Windows, atualização automática com canal oficial, certificação das integrações externas, conclusão integral dos 28 motores, validação científica independente, licenças e macOS. A V0.7 offline mantém-se como última candidata Windows comprovada até confirmação do novo pacote.

### R09B — confirmação e correção
V0.8.0-alpha.3 (commit 8031e6208d56727a6341327a6386e3909ccc57b7): CI Chromium anterior sinalizou falha real na importação por normalização numérica do JSON. Corrigido com payload_json canônico opaco; 58/58 testes locais completos, 3/3 jobs Core Windows/Linux e Science (50720006587). Regressão Chromium 50720006444 aprovada: 24 operações anteriores, 4 novas, exportação/importação, 29 capturas reais. Artefato 17403048967; evidências preservadas. Benchmark 120 otimizações, 100 experimentos de bootstrap (cobertura empírica 92/100) e contraexemplos da série solar; não validação científica independente.
Linux x64 V0.8.0-alpha.3 aprovado em CI 50720006582, artefato 17403543786, tar.gz SHA-256 95cb5b2dd93a77615a4384658c00d1dc457c70e1e66739eb3ad23017f1205346; autocheck do pacote baixado aprovado localmente. Windows: montagem científica e compilação R08 concluídas, testes instalados ainda em andamento; V0.7 não substituída. Matriz dos 28 motores: 16 com operação limitada, 11 parciais, 1 pendente, não porcentagem de conclusão. Documentação atualizada: a49d4d5241404eeded2de958b64cb023c320cde6.

## R10/R10B — encerramento da V1 operacional (21/12/2026)
A V0.8.0-alpha.3 Windows foi finalmente confirmada no run 50720006582, com 3 motores nativos no aplicativo instalado (PySR RMSE 0, PySINDy 5,49e-6, DoWhy 3,0403132151 vs efeito 3), upgrade, reinstalação, desinstalação e rollback com banco preservado. EXE SHA-256 677aa403e65ce9e94053c8474d40779b4868ef9d3d0b30fa2075eff034796137, 184.170.423 bytes; recuperável na Biblioteca.
V1.0.0: consulta Crossref consentida, triagem lexical de novidade, curiosidade, AR cronológico, SCM contrafactual, lotes cumulativos, memória lexical, auditoria/checklist e fila offline finita. Atualizador GitHub Releases opt-in com download SHA-256 e snapshot, execução manual autorizada. 28 motores com operação delimitada, 24 bancadas; não significa alcance universal. Código final e correção fixture SQLite Windows: e3f88d58dd71a327d5a4c37536f1d9b130bcdc60. CI Core Windows/Linux e Science 50723449542: 67/67 no job Science, 64/64 core + 3 skips esperados; Chromium 50723449544: passou 24 operações originais e novas operações (39 capturas); Linux final 50723449556 aprovado, SHA-256 0e81a1cd98a8f6bddcb3106c3b01832d13d01f7f7579e447e867b290dcdf1805, 40.684.656 bytes, autocheck local e backup aprovados. Windows V1 e publicação release ainda em CI 50723449556. Gate bloqueia publicação enquanto houver falha nos checks do mesmo commit.
Benchmark adicional NOAA Mauna Loa 576 meses 1974-2021: 144 teste, RMSE AR 0,405468 ppm vs persistência 1,348415 ppm (previsão de um passo com passado observado, não previsão futura ou causalidade). Consulta real Crossref com cinco DOIs, inclusive binário Linux. Limites explícitos: nenhum parecer externo, integração vizinha certificada ou assinatura digital, macOS não homologado.


## Encerramento comprovado — V1.0.0
Release estável oficial: https://github.com/douglascorreacavasso/HEUREKA-Motor-de-Descoberta-Cient-fica/releases/tag/v1.0.0. Código validado: `e3f88d58dd71a327d5a4c37536f1d9b130bcdc60`. Nenhum código de produção alterado no registro final.
- CI testes [50723449542](https://github.com/douglascorreacavasso/HEUREKA-Motor-de-Descoberta-Cient-fica/actions/runs/50723449542): Science 67/67, Core Windows e Linux 64 aprovados e 3 skips esperados em cada; esses três casos nativos aprovados em Science.
- CI GUI [50723449544](https://github.com/douglascorreacavasso/HEUREKA-Motor-de-Descoberta-Cient-fica/actions/runs/50723449544): Chromium aprovado, 24 bancadas exercitadas, 39 capturas reais; inclui operações avançadas e atualização.
- CI distribuição [50723449556](https://github.com/douglascorreacavasso/HEUREKA-Motor-de-Descoberta-Cient-fica/actions/runs/50723449556): Windows, Linux e publicação aprovados. Upgrade de V0.8, backup, teste do executável instalado, reinstalação, desinstalação e rollback preservando hash do SQLite. Linux x64 offline validado.
- Windows instalado: PySR 2.7.3 RMSE 0, PySINDy 2.1.0 RMSE 5,49228e-6, DoWhy 0.14 efeito 3,0403132151 (verdade sintética 3). Evidência no asset native-science-test.json. Resultados delimitados em referências sintéticas.
- Canal real: V1 reconhecida como atualizada; versão anterior simulada 0.9.0 encontrou V1. Download do EXE oficial conferido por SHA-256, snapshot SQLite de teste criado; nenhuma execução do EXE no ambiente Linux. Instalação validada em CI Windows separadamente.
- Windows: 184198718 bytes, SHA-256 `957a8d87386dc3d188744c5412ccb97502b8713054c6383c457ad4e08e1fbbdb`.
- Linux: 40684656 bytes, SHA-256 `0e81a1cd98a8f6bddcb3106c3b01832d13d01f7f7579e447e867b290dcdf1805`.
- Encerramento do escopo operacional V1: 24 bancadas e 28 operações motoras delimitadas; não equivale à autonomia científica ilimitada. Não homologados: PC independente/manual, macOS, GPU, certificação científica externa, assinatura digital e integração efetiva dos programas vizinhos. Auditoria jurídica de distribuição não concluída. Nenhuma rodada adicional obrigatória para o escopo V1.

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 65

1. Empacotar como plugin do Ateliê de Motores (contrato de entrada/saída, parâmetros, testes). Por quê: pedido direto: um programa de motores, não uma tela por motor
2. Publicar no GitHub o código que hoje está só no PC/DOCUMENTA-O-BASE. Por quê: o repositório está vazio
3. Publicar o código local (V0.4/V0.5) no repositório. Por quê: README/ficha dizem que existe localmente
4. Definir interface e primeira tela. Por quê: sem tela
5. Integração com MNEMOS e o grafo do Nerael. Por quê: são motores do ecossistema

### Da análise da estrutura do código

1. **Alta.** Juntar o PR #1 ou fechar e apontar para o MOTRIZ. Por quê: Duas cópias soltas vão ficar diferentes.
