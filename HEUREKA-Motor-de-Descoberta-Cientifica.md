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
