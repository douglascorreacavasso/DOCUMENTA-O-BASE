# TÊMIS — Motor Universal de Avaliação de Riscos

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="../../imagens-dos-programas/INV84%20-%20T%C3%8AMIS/INV84-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20T%C3%8AMIS.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV84 - TÊMIS](../../imagens-dos-programas/INV84%20-%20T%C3%8AMIS/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (balança dourada em anel tecnológico) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.


**Atualização:** [Evolução 0.5.0 — cinco motores de domínio, SKEPTIC e evidências](TEMIS-0.5.0.md). O texto abaixo preserva o estado histórico 0.4.0.
**Autor e direção:** Douglas Corrêa Cavasso | **Revisão técnica:** 17/12/2026 | **Versão local:** 0.4.0 (protótipo).
**Repositório independente previsto:** TEMIS-Avaliacao-de-Riscos. Consulta direta retornou 404; pesquisa por nome não encontrou resultado. A conexão GitHub atual permite editar repositórios existentes, mas não oferece criação de repositório. Este registro não é publicação do programa nem homologação.

## Finalidade
Investigar exposição, concentração, instabilidade, fragilidade de estratégias e consequências de decisões em finanças, comércio, operações, tecnologia, engenharia e projetos. Não executa ordens financeiras nem toma decisões automaticamente. Risco desconhecido não equivale a risco zero.

## Produto e identidade
Aplicação local Windows como plataforma-alvo; interface HTTP de loopback, 25 bancadas, ícone original de balança dourada em anel tecnológico (SVG, PNG, ICO). Paleta: fundo #090F1C, navegação #0D1524, painéis #121E30, dourado #E9BC69, ciano #5CDDDA, alerta #FF8386, confirmação #61D6A5, texto #E8EEF8. Referências funcionais: CISO Assistant Community, SimpleRisk, Eramba, Risk Analysis Editor, OpenProject, Persalys; interface própria, sem fusão de código externo demonstrada.

## Arquitetura e fluxo
```mermaid
flowchart TD
 A[Importar ou cadastrar caso] --> B[Validar dados, unidade, horizonte e evidências]
 B --> C[Registro de riscos e controles]
 C --> D[Estatística e simulação]
 C --> E[Análise causal e contrafactual]
 C --> F[Cascatas e árvore de falhas]
 D --> G[Testes de estresse e sensibilidade]
 E --> G
 F --> G
 G --> H[SKEPTIC: examinar premissas]
 H --> I[Comparar alternativas]
 I --> J[Revisão humana]
 J --> K[Relatório JSON e memória SQLite]
 K --> L[Reavaliar]
 L --> B
```
Python → serviço de análise → núcleo/adaptadores opcionais → resultado com premissas → persistência SQLite e SHA-256 → UI HTML/CSS/JS. API local: GET /demo, /api/session, /api/history, /api/run/{id}; POST /api/analyze com X-Temis-Token e {case,op,n,seed}. Caso: title, unit, horizon, threshold, risks (id, name, domain, p ou null, impact [mínimo, moda, máximo], reduce_p, reduce_impact, owner, evidence), edges (from,to,q); parâmetros especializados opcionais. Relatórios incluem versão e hash; hash não é assinatura. Sem integração externa ativa, sem criptografia em repouso e sem autenticação multiusuário.

## Bancadas e estado local
| Nº | Bancada | Estado / método |
|---:|---|---|
|1|Central de riscos|Registro, matriz, simulação e triagem|
|2|Financeiro|VaR, ES, drawdown, concentração e contribuição de variância|
|3|Comercial|Registro por domínio; especialização pendente|
|4|Operacional|Registro por domínio; filas pendentes|
|5|Projetos|Registro por domínio; PERT pendente|
|6|Estratégico|Registro por domínio; critérios multicritério pendentes|
|7|Tecnológico|Registro por domínio; FAIR pendente|
|8|Estratégias|Backtest cronológico de regra declarada, custos e referência|
|9|Cenários|Simulação de cenários fixos|
|10|Monte Carlo|Bernoulli, impactos triangulares e métricas de cauda|
|11|Estresse|Multiplicadores ilustrativos|
|12|Causal|Regressão ajustada; causalidade não identificada automaticamente|
|13|Sensibilidade|Variação local isolada|
|14|Cascatas|Grafo probabilístico e árvore lógica AND/OR opcional, 0.4|
|15|Resiliência|Simulação de recuperação e RTO|
|16|Incertezas|QMC Sobol de dois multiplicadores|
|17|Validação|Brier e cobertura VaR|
|18|Contrafactual|Cenários médios condicionados ao modelo|
|19|Monitoramento|Comparação de janelas e KS; não agendado|
|20|Memória|Histórico SQLite|
|21|Decisões|Alternativas e custos de mitigação|
|22|Alertas|Triagem de premissas|
|23|Relatórios|Histórico e exportação JSON|
|24|Modo aula|Guia inicial|
|25|Integrações|Contrato local; conexões externas pendentes|

## Pesquisa tecnológica
Integrados/testados no ambiente local: Python, SQLite, NumPy, SciPy, Statsmodels, NetworkX, scikit-learn. Candidatos de GitHub: [Qlib](https://github.com/microsoft/qlib), [skfolio](https://github.com/skfolio/skfolio), [Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib), [LEAN](https://github.com/QuantConnect/Lean), [QuantStats](https://github.com/ranaroussi/quantstats), [DoWhy](https://github.com/py-why/dowhy), [EconML](https://github.com/py-why/EconML), [pgmpy](https://github.com/pgmpy/pgmpy), [River](https://github.com/online-ml/river), [Evidently](https://github.com/evidentlyai/evidently), [SALib](https://github.com/SALib/SALib), [PyMC](https://github.com/pymc-devs/pymc), [SCRAM](https://github.com/rakhimov/scram), Pandera, Hypothesis, Optuna, OR-Tools, DuckDB e Apache ECharts.
Referências de distribuição/documentação externa: [Dakota](https://dakota.sandia.gov/), [OpenTURNS](https://openturns.github.io/openturns/), [Persalys](https://www.phimeca.com/en/design/software/), [OpenModelica](https://openmodelica.org/), [SimPy no GitLab](https://gitlab.com/team-simpy/simpy), [SCRAM](https://scram-pra.org/), CRAN decisionSupport, mc2d, PRA. ISO 31000, IEC 31010, COSO ERM, NIST SP 800-30 e FAIR são referências metodológicas, não certificações.
Integração planejada por contratos e processos isolados quando necessário; conferir licenças, dependências, proveniência e redistribuição antes de incorporar código. Qlib, skfolio, DoWhy, River, SALib, OpenTURNS, SimPy e SCRAM ainda não integrados.

## Métodos e incremento 0.4
Perda esperada isolada = p × média do impacto triangular; controles reduzem probabilidade inicial e impacto. Monte Carlo: eventos iniciais independentes, propagação por arestas e uma ativação por evento; ES95 = média da pior massa de 5%, não garantia de perda máxima. Backtest sem antecipação na regra, mas não prova ausência de seleção retrospectiva. Regressão não demonstra causalidade. Nova árvore de falhas estática: enumeração exata de até 16 eventos independentes distintos, 80 nós, profundidade 12; AND/OR; folhas repetidas referem-se ao mesmo evento. Probabilidades desconhecidas produzem intervalo conservador, sem estimativa pontual. Não modela falhas de causa comum, dependências temporais ou SCRAM. Parâmetro opcional fault_tree no caso, sob op=cascade, com folhas {"event":"R1"} e portas {"gate":"AND","children":[...]}. Probabilidade residual usa p × (1-reduce_p), não confunde magnitude de impacto com probabilidade.

## Integrações do ecossistema
Bolsa de Valores/PREGÃO: exposição e estratégias; VA/Marketron/MERCÚRIO/PERSUAS: margens, vendas, campanhas, fornecedores; MRC: robustez de padrões; MNEMOS: experiências; ONÍRIA: consequências; CERBERUS/ARGOS: severidade de falhas; HEFESTO/MATERIA/ROBOFICINA: confiabilidade; CAIN Autotelic e Arquiteto Infinity: risco experimental e de projeto; DOCUMENTA-O-BASE: documentação. Contratos devem incluir versão, origem, data disponível, unidades, evidências, hash e consentimento. Integrações não ativas.

## Evidências e homologação
Baseline local 0.3: 45/45 testes repetidos. 0.4: 53/53 testes unitários/HTTP aprovados, incluindo 8 novos de árvore de falhas (AND, OR, evento repetido, absorção lógica, desconhecido, entrada inválida, compatibilidade). JavaScript passa verificação de sintaxe. Chromium via harness de injeção dos ativos e ponte HTTP local: 25 telas, 21 execuções, validação da árvore; não equivale à navegação normal em Windows. Dados sintéticos. Não há homologação Windows, validação científica com dados reais nem certificação. Versão 0.3 preservada. Instalador compilado, atualização automática, rollback e revisão integral do protocolo pendentes.

## Continuidade e distribuição
1. Especializar domínios e formulários, com importação CSV e contratos versionados.
2. Integrar Qlib/skfolio, DoWhy, SALib/OpenTURNS, SimPy/River e SCRAM com referências independentes e testes.
3. Testar segurança, limites, dados reais autorizados e conexões ao ecossistema.
4. Aplicar [PROTOCOLO UNIVERSAL](../../PROTOCOLO.md) e [PTSA](../../PTSA_PROTOCOLO_V1.0.md) integralmente; preservar dados e versões.
5. Construir executável Windows e instalador único, testar instalação/atualização/reparo/rollback em VM limpa, capturas reais e release.
6. Publicar o código completo e documentação no repositório independente quando a criação estiver disponível. Não publicar chaves, bancos privados ou dados reais. Este registro é uma ficha técnica pública consolidada, não o ZIP nem os documentos binários.
