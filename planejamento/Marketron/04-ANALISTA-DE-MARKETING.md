# Analista de Marketing — especificação V1

**Estado:** desenho para desenvolvimento, 16/12/2026. Nome funcional provisório. Especialista independente para avaliação de campanhas próprias e aprendizado empírico. Não duplica o Pesquisador de Marketing: aquele investiga técnicas externas; este mede o resultado obtido e verifica as hipóteses no contexto dos nossos produtos.

## 1. Missão
Transformar dados autorizados de campanhas, publicações, vendas agregadas e observações em diagnóstico, testes, recomendações e memória comparativa. Distinguir alcance, cliques, conversas, vendas e atribuição. Não fabricar números nem atribuir causalidade por correlação. Sem métrica disponível, declarar ausência.

## 2. Bancadas
| Tela | Recursos |
|---|---|
| Central de dados | Importação CSV/JSON, registro manual, adaptadores CMP/VA opcionais, origem, cobertura e erros |
| Painel | Indicadores por produto, campanha, canal, variante, receita e período |
| Radar | Janelas comparáveis, tendências, volume de amostra, lacunas, sazonalidade e alertas |
| Funil | Alcance, interação, clique, conversa, conversão, gargalos e limites de atribuição |
| Laboratório A/B | Hipótese, métrica primária, grupos, duração planejada, tamanho de amostra, efeito, incerteza, correção múltipla |
| Comparação de técnicas | Agrupar receitas do Pesquisador, criativos e contexto; comparar resultados equivalentes, registrar contraexemplos |
| Otimizador | Recomendações priorizadas, justificativa, risco, amostra, ação proposta, simulação; aplicação sob aprovação do gerente |
| Memória de campanhas | Ligações entre produto, receita, variante, publicação, resultado, hipótese e decisão; versionamento e rollback de regras |
| Relatórios | Tabelas, gráficos, diagnóstico de qualidade, exportação CSV/JSON/HTML e resumo para Marketron |
| Modo aula | Dados fictícios rotulados, interpretação de CTR, teste A/B, amostra insuficiente, comparação de períodos |

## 3. Núcleo técnico
1. Ingerir dados sem modificar fontes. Validar esquema, unidade, fuso, granularidade, janela e tipo de evento; separar contagem única de eventos repetidos. Deduplicar chave de origem. Não interpretar métrica ausente como zero.
2. Calcular indicadores com denominador explícito: CTR por impressões quando disponíveis, cliques/alcance rotulado separadamente, conversão por denominador definido, custo por conversão quando houver custo e conversão observados. Não misturar métricas incompatíveis. Dados de VA são agregados autorizados, não copiar base pessoal de clientes.
3. Comparar janelas de calendário equivalentes, cobertura por dia e tendência por distância real; declarar base zero e insuficiência. Distinguir campanha, canal, produto e receita.
4. Planejar experimentos antes da coleta: objetivo, comparação, métrica principal, efeito mínimo de interesse, tamanho de amostra, duração e condição de encerramento. Usar teste de proporções quando hipóteses adequadas; correção Holm para múltiplos pares. Reportar intervalo de confiança e efeito, não só p-valor. Consultas repetidas exigem método sequencial apropriado ou análise planejada única. Se não houver randomização/grupos comparáveis, rotular observacional.
5. Relacionar padrões de mercado a evidência própria. Classificar receita: hipótese, em teste, evidência favorável, inconclusiva, desfavorável; manter contexto e data. MRC/MCRF podem ajudar a descobrir padrões, sem substituir validação. Não generalizar um resultado de um produto a todos.
6. Gerar recomendações com motivo, dados, alternativas e teste seguinte. Não alterar agenda, publicar ou aumentar custo sozinho. Retorno ao Marketron e ao Pesquisador para atualizar receitas mediante aprovação e versionamento.

## 4. Dados e contratos
MetricEvent: source, external_id, publication_id, campaign_id, product_id, variant_id, recipe_version, metric, value, denominator_type, period_start/end, collected_at, granularity. ExperimentPlan, AnalysisReport, Recommendation, RecipeFeedback, DecisionRecord. Manter histórico imutável de decisões e relatório por versão. Importação idempotente. Relatório contém cobertura, denominadores, método, efeito, incerteza, limitações e referências de métricas. Exportar apenas dados necessários; segredos e dados pessoais não entram em relatórios.

## 5. Desenvolvimento
A1: importação, validação, deduplicação, indicadores e painel. A2: Radar, funil, comparação por contexto e qualidade dos dados. A3: laboratório com planejamento, correção múltipla, relatório e amostras insuficientes. A4: memória de receitas, retorno ao Pesquisador/Marketron e propostas de otimização. A5: gráficos, modo aula, contratos opcionais CMP/VA, instalação e homologação. Reutilizar M01/M15/M16/M17 do Marketron com testes de equivalência.

## 6. Aceite
- Corpus sintético rotulado e corpus próprio autorizado: reconciliar somas por campanha e canal, impedir duplicatas e distinguir desconhecido de zero.
- Testes com denominador zero, unidade incompatível, data futura, amostra pequena, empate, diferença clara, dados ausentes e comparações múltiplas. Conferir contra cálculos independentes.
- Receitas iguais em produtos diferentes não são automaticamente agregadas; registrar resultado negativo e impedir promoção de hipótese como verdade.
- Recomendações reproduzíveis com dados e método; reexecução não modifica agenda nem publicações. Exportar RecipeFeedback e verificar importação pelo Pesquisador.
- Homologar com dados locais sem CMP/VA, testes de regressão, relatório e instalador Windows.

## Requisitos transversais
Aplicação desktop Windows utilizável isoladamente, com banco SQLite próprio, interface e identidade próprias, documentação e modo aula com dados fictícios, instalador único, atualização e rollback conforme protocolo universal/PTSA. Reutilizar bibliotecas e ferramentas existentes mediante contrato versionado, sem copiar integralmente outros programas nem exigir suas instalações para o núcleo local. Cada especialista tem histórico, diagnóstico, exportação e importação manual; integração com Marketron por arquivo ou API local autenticada, opcional. Modo sem IA e custo zero por padrão; conectores com IA/custo só mediante autorização e verificação de capacidades. Respeitar licenças, termos de acesso, consentimento, privacidade e limites de plataformas. Não copiar marcas, artes ou textos de terceiros; não inventar especificações, resultados ou provas. Sem chamadas externas no modo aula.

Contratos comuns em ARQUITETURA-ESPECIALISTAS.md. Evidências reais, testes unitários, integrados, regressão e homologação Windows são exigidos antes de anunciar conclusão. Não há código nem instalador aprovado por esta especificação.
