# TÊMIS — Motor Universal de Avaliação de Riscos | evolução 0.5.0
**Autor e direção:** Douglas Corrêa Cavasso. **Data:** 17/12/2026. **Estado:** protótipo local testado, não homologado.
Ficha de arquitetura anterior: [TÊMIS 0.4.0](TEMIS.md). O repositório independente TEMIS-Avaliacao-de-Riscos retornou 404 novamente. A conexão não disponibiliza criação de repositório. Esta publicação é exclusivamente documental.

## Incrementos implementados e testados
Os cinco domínios que apenas filtravam o registro universal passaram a executar modelos próprios, mantendo o registro separado para evitar dupla contagem. A interface conserva 25 bancadas, ícone, cores, histórico SQLite e motores anteriores. Formulários dos cinco domínios permitem editar parâmetros e aplicar o modelo sem JSON. Novo botão Salvar caso exporta JSON reutilizável. Corrigida regressão na renderização de comparação de cascatas com árvore lógica opcional; fechamento explícito das conexões SQLite do serviço.

| Bancada | Operação API | Modelo / resultado |
|---|---|---|
| 03 Comercial | commercial | Demanda triangular, margem, custos fixos, lucro, P(prejuízo), ponto de equilíbrio, ES95 |
| 04 Operacional | operational | Fila M/M/c, Erlang C, utilização, espera, capacidade e excedência; instabilidade explícita quando utilização >= 100% |
| 05 Projetos | project | DAG de precedência e Monte Carlo triangular, duração P90, atraso e frequência no caminho crítico |
| 06 Estratégico | strategic | Média ponderada de notas subjetivas 0–100 e sensibilidade individual dos pesos |
| 07 Tecnológico | technological | Perdas compostas Poisson-triangulares, frequência, magnitude, VaR/ES e controles |
| 22 Alertas / SKEPTIC | skeptic | Triagem + cenários residual, meia eficácia de controles, controles indisponíveis, choque de premissas +50% |

## Contratos e premissas
POST /api/analyze mantém caso, op, n, seed e token local. Novos campos opcionais: commercial (demand, price, unit_cost, fixed_cost); operational (arrival_per_hour, service_per_hour, servers, max_wait_hours); project (deadline, tasks com id, duration, depends_on); strategic (criteria com name/weight, alternatives com name/scores, weight_change); technological (events_per_horizon, loss_per_event, frequency_reduction, severity_reduction). Ausência produz “não informado”, não zero. Registro continua disponível via op=register/domain. Projeto limita 80 tarefas, 2 milhões de tarefas-amostras, rejeita ciclos; sem restrições de recursos ou calendários. Modelo operacional estacionário assume chegadas Poisson, serviços exponenciais e servidores idênticos. Modelo comercial não prevê vendas. Notas estratégicas não são probabilidades. Tecnológico assume frequência constante <=20 eventos/horizonte e severidades independentes; não é implementação FAIR certificada. SKEPTIC usa semente comum, cenários ilustrativos e limite de carga; não calibra plausibilidade nem prova causalidade.

## Evidências verificadas localmente
- Baseline 53/53; após incremento **74/74 testes unitários/HTTP aprovados** (21 novos). Referências determinísticas para lucro e caminho crítico, fórmulas M/M/1 e M/M/2, média analítica Poisson, controles, desconhecidos, ciclos, reprodutibilidade, regressão.
- **25 bancadas renderizadas, 21 execuções**, zero erros JS no harness Chromium com ponte HTTP. Edição comercial, exportação de caso e relatório, SKEPTIC e JSON inválido testados. Navegação direta continua bloqueada por ERR_BLOCKED_BY_ADMINISTRATOR; não é teste Windows.
- Solicitação 100.000 amostras para comercial, projetos, tecnológico e SKEPTIC por cenário; operacional e estratégico são cálculos analíticos. Dados sintéticos. Resultados e logs estão no pacote local, não publicados como código neste repositório.
- Pacote TEMIS-0.5.0-local.zip, SHA-256: 7813e23b9c77768bec4bcfd240c613b87ec2ba8858e3ad16e538cbab9b568de1. Integridade ZIP e manifesto verificados. Versão 0.4 preservada separadamente.

## Pendências de homologação
Integrações Qlib, skfolio, DoWhy, River, SALib, OpenTURNS, SimPy, SCRAM e demais candidatos; dependências não instaladas não foram simuladas como integrações. A tentativa de resolução de SimPy falhou novamente. Integrar PREGÃO, Bolsa, VA, Marketron, MRC e outros mediante contratos e dados autorizados. Formulários avançados restantes, importação CSV, gestão de casos, monitoramento agendado e aprendizado incremental, segurança e migração/recuperação. Validar com dados reais, licenças e testes de robustez. Aplicar [Protocolo Universal](../../PROTOCOLO.md) e PTSA integralmente, compilar/testar instalador Windows em VM limpa, atualização/reparo/rollback, publicação do código e releases no repositório independente. Nenhuma homologação ou certificação alegada.
