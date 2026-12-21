# ÁGORA — Simulador de Mercados Artificiais

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="../imagens-dos-programas/INV82%20-%20%C3%81GORA/INV82-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20%C3%81GORA.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV82 - ÁGORA](../imagens-dos-programas/INV82%20-%20%C3%81GORA/LEIA-ME.md) · 0 imagens.

**Autor e idealização:** Douglas Corrêa Cavasso. **Prioridade:** altíssima. **Data:** 17/12/2026. **Versão local:** 0.4.0-alpha. **Nome de repositório pretendido:** AGORA-Simulador-de-Mercados.

## Estado e escopo
Laboratório econômico multiagentes independente para construir, comparar e estudar economias artificiais: bolsa, comércio, licitações experimentais, produção, consumo e emergências. Ágora remete ao espaço público e comercial grego. Somente simulação; não opera corretoras, não envia lances reais e não promete previsões. Em consulta desta sessão, o repositório pretendido retornou 404 e a busca por AGORA nas instalações não encontrou resultados. O conector não oferece criação de repositório; esta ficha é publicada separadamente no acervo central, sem representar publicação do código. O número de catálogo fica pendente de consolidação para evitar colisão com outros novos projetos.

## Histórico técnico
- 0.1: motor sintético de um bem, perfis heterogêneos, choques, auditoria, Gini e HHI; dez áreas, exportação JSON/CSV.
- 0.2: 25 abas navegáveis; organização visual inspirada em terminais financeiros (Fincept Terminal), implementação própria, sem fork; comparação de 2/4/8/16 mundos em lotes cooperativos.
- 0.3: livro contínuo independente CDA, preço-tempo, reserva de caixa/estoque, cancelamento, expiração, preenchimento parcial, prevenção de autonegociação e latência virtual; adaptador Mesa/SimPy escrito, ainda não validado com dependências reais.
- 0.4: terceiro motor independente de economia produtiva, três bens, reserva natural finita, extração, transformação, contratação e salários por ciclo, compras de insumos, venda a famílias, consumo, choque de demanda, preços heurísticos, exportação e auditoria. Bancada Empresas conserva ranking original de vendedores.

## Arquitetura
Interface local -> configuração validada -> seleção de motor -> relógio e agentes -> eventos e transferências -> auditoria -> métricas -> exportação/relatórios -> integrações. Motor nativo JS de mercado simples, CDA e produção têm experimentos e estados separados. Não misturar livros, relógios ou relatórios. Futuro: orquestrador multiprocesso, adaptadores isolados Python/Rust, catálogo DuckDB/Parquet, validação de eventos versionados e contratos locais. Plataforma final pretendida: desktop Windows x64; atual protótipo HTML autocontido e modular, sem backend, API paga ou acesso financeiro real. O index público será vitrine de download; não confundir protótipo portátil com instalador. Avaliar Tauri/PySide6 e empacotamento antes de declarar suporte. Protocolo Universal e PTSA do acervo são referência obrigatória; homologação ainda pendente.

## Pesquisa e reaproveitamento
| Tecnologia | Papel | Estado |
|---|---|---|
| [Fincept Terminal](https://github.com/Fincept-Corporation/FinceptTerminal) | referência funcional de interface | mimetismo organizacional próprio |
| [ABIDES](https://github.com/abides-sim/abides) e [variante JPMC](https://github.com/jpmorganchase/abides-jpmc-public) | eventos e mercados reativos | planejado |
| [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) | replay histórico | planejado |
| [HftBacktest](https://github.com/nkaz001/hftbacktest) | replay de microestrutura e filas | planejado |
| [Mesa](https://github.com/mesa/mesa) / [SimPy](https://simpy.readthedocs.io/) | agentes e eventos discretos | adaptador experimental, runtime não validado |
| [Bristol Stock Exchange](https://github.com/davecliff/BristolStockExchange) | benchmark didático do livro | candidato |
| [AlphaTrade/JAX-LOB](https://github.com/KangOxford/AlphaTrade) | aceleração de experiências | candidato |
| [Eurace@Unibi](https://github.com/ETACE/eurace_unibi) | famílias, empresas, macroeconomia | candidato |
| [GAMA](https://gama-platform.org/) | economia espacial | candidato |
| [NetLogo BehaviorSpace](https://docs.netlogo.org/behaviorspace.html) | desenho de experimentos | candidato |
| [Repast](https://repast.github.io/repast_simphony.html) | modelagem de sociedades | referência |
| [oTree](https://www.otree.org/) | experimentos comportamentais | candidato |
| Lightweight Charts, ECharts, Plotly | visualização | candidatos |
| River, PettingZoo, Ray, Optuna, SALib, pyABC | aprendizado e experimentação | candidatos |
| DuckDB, Parquet, NetworkX, QuantLib, Hypothesis | dados, grafos, matemática, testes | candidatos |
| BCB, IBGE/SIDRA, PNCP, FRED/ALFRED, Banco Mundial | séries públicas e calibração | planejado, verificar licença e data de disponibilidade |

Referências de método: ODD/TRACE, replicação por sementes e análise de sensibilidade. Backtest histórico não implica impacto endógeno das próprias ordens. Antes de reutilizar código, revisar licença de cada versão, dependências, compatibilidade e avisos; não fundir indiscriminadamente nem alegar integração já feita.

## Bancadas (ordem da interface 0.4)
| Nº | Aba | Estado/aceite |
|---:|---|---|
|01|Central de controle|execução, indicadores e auditoria nativos|
|02|Criação de mercados|configuração e presets; editor avançado pendente|
|03|Fábrica de agentes|perfis e saldos; editor de políticas pendente|
|04|Livro de ofertas|CDA independente; replay calibrado pendente|
|05|Mesa de comércio|comércio de bem único; integração multibem pendente|
|06|Licitações|disputa simplificada, sem conformidade jurídica certificada|
|07|Laboratório de empresas|novo motor produtivo; balanços e contratos complexos pendentes|
|08|Consumidores|poder de compra e perfis; ligação à produção pendente|
|09|Oferta e demanda|profundidade residual; elasticidades pendentes|
|10|Eventos e crises|choques; falências e contágio pendentes|
|11|Inflação|variação de bem único; cesta real pendente|
|12|Monetário|auditoria de moeda; bancos e crédito pendentes|
|13|Intervenção|choque manual; regras dinâmicas pendentes|
|14|Estratégias|comparação descritiva; políticas avançadas pendentes|
|15|Risco|indicadores descritivos; calibração pendente|
|16|Reprodução histórica|visualização CSV, sem execução histórica|
|17|Aprendizado|crença heurística, sem treinamento ML|
|18|Descobertas|estatística descritiva; replicação científica pendente|
|19|Mundos comparativos|lotes cooperativos; multiprocessamento pendente|
|20|Rede de agentes|grafo 2D; 3D pendente|
|21|Fórmulas|indicadores; DSL segura pendente|
|22|Banco de experimentos|resumos e exportação; banco persistente pendente|
|23|Integrações|catálogo e contratos; conexões reais pendentes|
|24|Relatórios|JSON/CSV e auditoria; relatórios especializados pendentes|
|25|Modo aula|exercícios iniciais; currículo completo pendente|

## Modelo produtivo 0.4
Firmas extrativas geram até duas unidades por trabalhador e ciclo retirando de reserva finita; firmas de alimentos e ferramentas adquirem matéria-prima pelo menor preço disponível e transformam uma unidade em uma unidade de produto, limitadas pelo trabalho. Famílias recebem salário uniforme por ciclo e compram/consomem conforme demanda estocástica; choque altera probabilidade de compra. Preços variam por estoques. Valores em centavos inteiros. Sem endividamento, produção de capital, impostos, falência jurídica ou renovação da reserva. Estado auditado a cada ciclo: caixa total fixo; reserva + extração = inicial; matéria-prima extraída = estoque bruto + transformação; produto transformado = estoques + consumo; saldos não negativos. Exportação agora inclui schema agora.production.v1, config, summary, audit, firms, households, history, events. Não é contabilidade patrimonial completa. Cenário default esgota a reserva, concentra caixa e termina sem empregados; isso é consequência do modelo simplificado, não validação macroeconômica.

## Contratos propostos
Envelope agora.event.v1: experiment_id, engine, engine_version, scenario_hash, sequence, virtual_time, time_unit, kind, actor_id, payload, provenance. Interfaces capabilities, validate, run, normalize, health; isolamento, timeout e cancelamento, sem segredos ou execução arbitrária. Bolsa de Valores recebe métricas; PREGÃO cenários de disputa lícitos; MRC padrões candidatos; CAIN ações/observações; VA e Marketron cenários comerciais; MERCÚRIO dados; TÊMIS risco; PERSUAS intervenções; MNEMOS experiências; ONÍRIA trajetórias; ATLAS restrições; CERBERUS invariantes; Infinity/RIP orquestração. Nenhuma integração externa está conectada. Hipóteses não são fatos confirmados.

## Identidade
Templo grego estilizado, gráfico e círculo de conexões. SVG mestre, PNG e ICO no pacote local. Ouro #E6C179, jade #45D7B0, fundo #07131F, painéis #102432, bordas #263C4C, texto #E9F1F5 e secundário #A3B6C3. Terminal escuro e organização em quatro grupos, sem copiar ativos de terceiros.

## Validação local 17/12
Node: 26/26 testes passaram, incluindo 90 cenários originais, 40 CDA e 50 produtivos (180 ao todo). Chromium headless: 25 abas navegadas, 25 capturas, nenhum erro JS não tratado, exportação e auditoria do livro e produção verificadas. Cenário produtivo: 12 empresas, 60 famílias, 100 ciclos, 1500 unidades extraídas, 762 alimentos, 738 ferramentas, 1802 transações de bens, 6516 unidades de demanda não atendida, caixa total 180000 centavos, diferenças físicas zero, auditoria OK. Não houve teste de instalação Windows nem validação empírica. Teste do HTML por set_content; política do Chromium impediu file://. O pacote e capturas continuam locais, não anexados aqui.

## Plano de continuidade
1. Preservar 0.3/0.4 e publicar código em repositório independente assim que criação for possível.
2. Validar adaptadores ABIDES, Mesa/SimPy, NautilusTrader e HftBacktest em ambientes fixados; comparar cenários e documentar diferenças.
3. Expandir cadeia produtiva, firmas, famílias, bancos, crédito, cesta de inflação, contágio e regras de licitação.
4. Implementar paralelismo real, aprendizagem com holdout, replicação de descobertas e persistência de checkpoints.
5. Integrar ecossistema por contratos, modo aula e visualização 3D.
6. Preparar index de apresentação, instalador único que instala/atualiza/repara, rollback, logs, releases, testes limpos Windows e evidências PTSA. Nenhuma homologação integral declarada.

## Inventário local
AGORA-Portatil.html, index.html de execução local (histórico), engine.js, book.js, book-ui.js, production.js, production-ui.js, app.js, extras.js, style.css, assets/agora.{svg,png,ico}, adapters/mesa_simpy.py, tests, evidence, docs, galeria e SHA256SUMS. Documentação histórica inclui plano mestre, pesquisa, arquitetura V02, modelo ODD, contratos, rodada 03 e rodada 04. O arquivo presente é ficha técnica consolidada em Markdown; Word, binários, capturas e publicação do projeto próprio pendentes. Não substituir os documentos oficiais do acervo.

## Atualização incremental — 17/12/2026 — 0.5.0-alpha
Versão local corrente 0.5.0-alpha, substitui o status de versão anterior desta ficha, sem apagar seu histórico. Quarto motor nativo independente (extensão de produção): crédito financiado por caixa preexistente, limite por empresa, prazo, juros simples, amortização, inadimplência e baixa de principal não recuperado. Uma dívida aberta por empresa; nova concessão após liquidação ou baixa é permitida. Não há emissão monetária, depósitos, score, garantias ou falência jurídica. Cesta de dois bens (alimentos e ferramentas), pesos fixos e preços médios anunciados, base 100; não representa IPCA. Abas 11 e 12 compartilham o novo mundo, preservando os painéis do motor original.

Mundos comparativos do motor original agora usam Web Workers independentes, 2/4/8/16 mundos e até 8 trabalhadores concorrentes, com cancelamento, fallback cooperativo e ordem determinística. Sem medição de ganho de velocidade; não se estende aos demais motores.

Validação local desta rodada: 31/31 testes Node, 240 cenários de estresse (90 mercado, 40 CDA, 50 produção, 60 crédito), 25/25 abas navegadas e capturadas no Chromium, sem erros JS não tratados; lotes 2/4/8/16 idênticos ao sequencial, cancelamento e fallback testados. Exportação de crédito e auditoria aprovadas. Cenário padrão: 12 firmas, 60 famílias, 100 ciclos, crédito concedido 22102, principal pago 450, perdas 14185, saldo aberto 7467, juros recebidos zero, 18 inadimplências, caixa total 220000, patrimônio do banco 25815 centavos fictícios. Cesta final 299,8485; cenário separado testou juros positivos. Integridade do ZIP e manifesto SHA-256 verificada localmente. Sem homologação Windows ou validação empírica.

Repositório próprio novamente retornou 404; busca AGORA sem resultado; conector não oferece criação de repositórios. Código, capturas e pacote 0.5 permanecem locais. Pendências: integração e execução reais dos motores externos, aprendizagem, falências e contágio, política monetária e depósitos, persistência de checkpoints, 3D, contratos externos, instalador único, atualização/rollback e homologação PTSA. Não declarar versão final.

## Rodada 1/5 — 17/12/2026 — ÁGORA 0.6.0 experimental
[Código-fonte executável publicado na pasta de preparação](../codigo-em-preparacao/AGORA/v0.6.0/README.md): edição HTML portátil, 14 módulos JS, CSS, app.html, SVG e portal de apresentação, com SHA de blob conferido para os 18 arquivos executáveis/visuais. Os testes completos, scripts auxiliares, documentos históricos, adaptadores candidatos, JSON, ICO/PNG e 25 capturas permanecem no ZIP local. Repositório independente AGORA-Simulador-de-Mercados ainda retornou 404; não houve criação, release ou homologação Windows. Pasta de preparação não é uma release do ÁGORA.

Quinto motor nativo independente: rede interbancária dirigida em anel, exposições fixas, falência por insolvência ou falta de liquidez, perdas em ondas com recuperação interbancária zero, fornecedores fixos, falência por falta de insumo, salários, produção e pagamentos. Cascata inspirada em redes de crédito; não é implementação do algoritmo completo de Eisenberg-Noe nem DebtRank. BC artificial: Taylor defasada com limites, meta de inflação por ciclo, piso de caixa sobre depósitos para concessão, ELA a bancos solventes limitada por carteira e teto, amortização; sem resolução bancária, compensação proporcional, seguro de depósitos ou contabilidade completa de BC. Auditorias de dinheiro, materiais e ELA. Comparação pareada com mesma seed e ruídos comuns. Quatro motores históricos preservados. Lotes Web Workers para cinco motores, 2/4/8/16 mundos, até oito workers; fallback cooperativo e cancelamento. Itens 07–12 funcionais no escopo experimental, não homologados.

Experimento sintético: seed 42, 60 ciclos, 4 bancos, 24 firmas, choque no ciclo 12 (65% demanda/caixa em firmas e solicitação de saque 70% no banco zero). Sem BC/com BC: falências bancárias no ciclo 12 4/0; primeira falência ciclo 12/24; falências finais 4/4; profundidade 4/4; secundárias 3/3; perdas interbancárias 3600/3600 centavos fictícios; firmas falidas 12/12; por fornecedor 3/3; produção bruta acumulada 3993/4034; ELA concedida/amortizada/aberta 0/0/0 contra 897/892/5. Auditorias zeradas. BC atrasou a cascata, não evitou o colapso. Controle sem choque seed 42: falências 0/4, fragilidade estrutural do modelo; não inferir efeitos sobre economias reais.

Fatos estilizados, diagnóstico interno sem calibração: correlação inflação-ociosidade -0,4090/-0,2808; assimetria de tamanho das firmas +0,3038/+0,3038 (12 sobreviventes, capacidade inicial heterogênea); DP crescimento bruto 1,5799%/1,4883%; autocorrelação módulo crescimento -0,0169/+0,0419 (clustering não demonstrado). Em 30 pares, correlação negativa 23/30 e 22/30, assimetria positiva 26/30 e 27/30, média falências bancárias 4,00/3,87. Sem significância, calibração ou comparação empírica. Produção bruta não é PIB; ociosidade não é desemprego oficial; cesta de preços anunciados inclusive firmas falidas não é IPCA. Referências: Eisenberg & Noe (2001), DOI 10.1287/mnsc.47.2.236.9835; Federal Reserve, Policy Rules and How Policymakers Use Them; literatura de validação ABM.

Validação: 38/38 testes Node, 240 cenários anteriores reexecutados + 100 novos = 340; 30 pares diagnósticos adicionais. Chromium: 25/25 abas, 25 capturas reais, 0 erros JS não tratados, exportação do par, 2 mundos por motor em workers com igualdade sequencial, 4/8/16 no sistêmico, cancelamento e fallback. Sem instalação limpa Windows, homologação científica ou integração externa efetiva. Próxima prioridade rodada 2/5: aprendizagem autônoma, experimentos de descoberta e ablação das políticas do BC, separação de treino e validação e teste fora da amostra. Preservar evidências, não declarar versão final.
