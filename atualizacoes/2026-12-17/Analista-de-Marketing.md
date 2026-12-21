# Analista de Marketing — arquitetura ampliada e plano de engenharia

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="../../imagens-dos-programas/INV02%20-%20Analista%20de%20Marketing/INV02-I00%20-%20ICONE%20oficial%20-%20Analista%20de%20Marketing.png" width="56" align="left"> Ícone oficial: ícone já existente no repositório do programa.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV02 - Analista de Marketing](../../imagens-dos-programas/INV02%20-%20Analista%20de%20Marketing/LEIA-ME.md) · 0 imagens.

Revisão: 17/12/2026. Autor e direção: Douglas Corrêa Cavasso.
**Modalidade:** desktop local, Windows prioritário; Python/Tkinter existente; sem IA generativa obrigatória. Versão candidata de continuidade da linha V0.5.0 observada no código; nenhuma nova release homologada. A raiz index.html é vitrine, não aplicativo web. Repositório: https://github.com/douglascorreacavasso/Analista-de-Marketing.

## 1. Missão e limites
Investigar campanhas próprias autorizadas, comparar características dos materiais, medir desempenho, testar hipóteses, registrar resultados positivos e negativos, aprender com evidências e recomendar próximos experimentos ao Marketron. O Pesquisador investiga mercado; o Criador produz; o Publicador distribui; o Analista mede. Não publica, modifica preços, orçamento ou agenda autonomamente. Não confundir correlação, previsão, causalidade e atribuição. Ausência não é zero; dados simulados não são aprendizado real.

## 2. Baseline e continuidade
O repositório já existia em main. Foram observados app/__main__.py, app/motor.py, app/campanhas.py, app/ab.py, app/arquivos.py, app/experiencia.py, documentos/ESPECIFICACAO.md e index.html. A interface Tkinter contém indicadores, importação JSON, laboratório A/B, exportação e modo aula; há rede local de experiências, SQLite e contratos AnalysisReport/ABReport. Não substituir por um protótipo inferior. A edição HTML local V0.2 (11 bancadas, ícone ciano/dourado, servidor Python/SciPy/Statsmodels) é referência de interface paralela, não a mesma linha de versão; seus arquivos binários e fontes ainda não foram incorporados nesta revisão. A comparação de padrões agora possui módulo app/padroes.py, operação comparar_padroes no motor, exemplo na interface e nove testes unitários propostos. Resultados de CI e homologação Windows precisam ser confirmados separadamente.

## 3. Referências de mimetismo e integração
Rill (https://github.com/rilldata/rill) é a referência primária para navegação analítica, filtros e exploração; Umami (https://github.com/umami-software/umami) para métricas e aquisição; Tabler (https://github.com/tabler/tabler) para componentes, Apache Superset para exploração e Perspective para tabelas. Mimetismo funcional e layout original, sem copiar marcas. Antes de importar código, fixar revisão, auditar licenças e dependências, medir integração versus adaptação. O fork/mesclagem não ocorreu nesta rodada. Preferir bibliotecas leves; plataformas pesadas como Matomo/PostHog via conectores opcionais. Núcleo funciona offline.
 
| Camada | Repositórios candidatos e aproveitamento |
|---|---|
| Interface | https://github.com/rilldata/rill ; https://github.com/umami-software/umami ; https://github.com/tabler/tabler ; https://github.com/apache/superset ; https://github.com/metabase/metabase ; https://github.com/perspective-dev/perspective ; https://github.com/apache/echarts ; https://github.com/evidence-dev/evidence ; https://github.com/lightdash/lightdash |
| Dados | https://github.com/duckdb/duckdb ; https://github.com/pola-rs/polars ; https://github.com/dlt-hub/dlt ; https://github.com/airbytehq/airbyte ; https://github.com/OpenRefine/OpenRefine ; https://github.com/matomo-org/matomo ; https://github.com/PostHog/posthog ; https://github.com/plausible/analytics |
| Ciência | https://github.com/growthbook/growthbook ; https://github.com/google/meridian ; https://github.com/facebookexperimental/Robyn ; https://github.com/pymc-labs/pymc-marketing ; https://github.com/facebookincubator/GeoLift ; https://github.com/google/matched_markets ; https://github.com/facebookexperimental/siMMMulator ; https://github.com/py-why/dowhy ; https://github.com/statsmodels/statsmodels |
| Aprendizado | https://github.com/online-ml/river ; https://github.com/evidentlyai/evidently ; https://github.com/lightgbm-org/LightGBM ; https://github.com/Breakthrough/PySceneDetect ; https://github.com/scikit-learn/scikit-learn ; https://github.com/optuna/optuna ; https://github.com/mlflow/mlflow ; https://github.com/Nixtla/mlforecast |

Fontes e distribuições externas: Orange (https://orangedatamining.com), KNIME (https://www.knime.com), jamovi (https://www.jamovi.org), JASP (https://jasp-stats.org), Gretl (https://gretl.org), R/CRAN (https://cran.r-project.org), Quarto (https://quarto.org), Airbyte (https://docs.airbyte.com/integrations). Orange/KNIME são referências para laboratório visual; jamovi/JASP/Gretl para análise científica. Nenhuma redistribuição automática: componentes GPL/AGPL, source-available, enterprise e conectores podem ter condições próprias. Elaborar SBOM, avisos e revisão de licenças por versão, manter código próprio separado e testar compatibilidade.

## 4. Mapa dos 80 módulos candidatos (não são 80 instalações)
| IDs | Grupo | Capacidades e tecnologias, na ordem |
|---|---|---|
| 01–10 | Dados | Tráfego Matomo; campanhas Umami; comportamento PostHog; importação dlt; conectores Airbyte; banco DuckDB; Polars; Arrow; Parquet; dbt Core |
| 11–20 | Ciência | Statsmodels; SciPy; NumPy; Pingouin; PyMC; ArviZ; DoWhy; EconML; CausalImpact; HEUREKA/PySR |
| 21–30 | Marketing | Meridian; Robyn; PyMC-Marketing; GrowthBook; siMMMulator; CLV PyMC; segmentação Scikit-learn; RFM DuckDB; funil PostHog/DuckDB; conversões VA |
| 31–40 | Previsão | StatsForecast; MLForecast; Prophet; Darts; tendências SciPy; sazonalidade Statsmodels; Optuna; pymoo; OR-Tools; ONÍRIA |
| 41–50 | Multimídia | Fotografia OTA/OCROTA; vídeo OCROTA/VID&A; interfaces CIS; padrões MRC; ImageHash; OpenCV; OCR Tesseract/PaddleOCR; PySceneDetect; Librosa/ORFEU; FFmpeg/VID&A |
| 51–60 | Aprendizado | River; MNEMOS; MRC; Evidently; PyOD; Scikit-learn; LightGBM; SHAP; MLflow; GÊNESIS |
| 61–70 | Visualização | Superset; ECharts; Plotly; Vega-Lite; Cytoscape.js; React Flow; Leaflet; Quarto; ReportLab/Pandoc; OpenPyXL/XlsxWriter |
| 71–80 | Engenharia | RIP Studio; CMP; Great Expectations; Pandera; Pytest; Hypothesis; CERBERUS; Pydantic/JSON Schema; MLflow/SHA-256; recomendações próprias/MRC |

## 5. Interface e identidade
Manter a identidade já existente no repositório (azul noturno e dourado, ícone identidade_visual) até a migração controlada. Proposta da interface paralela: #0B1320, #101B2B, #142235, #25384C, #63F3D3 ciano-menta, #599DFF azul, #F3C779 dourado, #EAF3FA texto, #92A6BB secundário. Símbolo: olho analítico geométrico, gráfico e núcleo dourado. Aplicar a mesma marca na janela, atalho, barra e instalador somente após teste. Não substituir os arquivos aprovados sem aprovação e verificação visual.
Topo: projeto, importar, validar, período, relatório. Esquerda: bancadas e filtros. Centro: área de trabalho com KPIs, gráficos, tabelas e edição. Direita: cobertura, hipóteses, metodologia, evidências e ações. Rodapé: progresso, logs e estado dos motores.
25 bancadas alvo: 01 Comando; 02 Importação; 03 Explorador; 04 Campanhas; 05 Concorrentes (dados públicos permitidos); 06 Fotografias; 07 Vídeos; 08 Textos; 09 Públicos agregados; 10 Comportamento; 11 Conversões; 12 Funis; 13 Estatística; 14 Causal; 15 A/B; 16 Previsão; 17 Simulador de campanhas; 18 Orçamento; 19 Aprendizado; 20 Rede de padrões; 21 Recomendações; 22 Relatórios; 23 Integrações; 24 Validação; 25 Modo aula. Cada tela terá estados vazio, carregando, erro, resultado e exemplo; teste real de navegação, filtros e operações.

## 6. Fluxograma
```mermaid
flowchart TD
 A[Fontes autorizadas e arquivos] --> B[Validar origem, esquema e cobertura]
 B --> C[Dados locais: SQLite atual; DuckDB e Parquet alvo]
 C --> D[Indicadores, funis e criativos]
 D --> E[Comparação por contexto e hipóteses]
 E --> F[Testes A/B e modelos quando adequados]
 F --> G[Validação e classificação de evidência]
 G --> H[Memória de campanhas e contraexemplos]
 H --> I[Recomendação com justificativa]
 I --> J[Aprovação humana / Marketron]
 J --> A
```

## 7. Aprendizado especializado
Características: cores, contraste, luminosidade, enquadramento, duração, ritmo, áudio, título, CTA, horário, canal, formato, oferta, preço, orçamento, público agregado e contexto. Identificar versões e origem; comparar períodos e contextos compatíveis; separar treino/teste temporal, evitar vazamento e dupla contagem; avaliar confusão, sazonalidade, cobertura e drift. Dados de aula em namespace isolado. Classificação: E0 desconhecido; E1 observação; E2 indício; E3 associação estatística; E4 associação robusta em validação externa; E5 experimento controlado; E6 replicação independente. Não promover por p-valor isolado; considerar efeito, incerteza, desenho, tamanho amostral, multiplicidade e custos. Modelos Meridian/Robyn/PyMC exigem histórico, variação, diagnósticos e hipóteses adequadas; não executar à força com poucos dados.

### PatternReport — contrato candidato implementado
Entrada JSON tipo comparar_padroes, produto_id, canal, atributo, valor_a, valor_b, inicio/fim ISO, natureza (demonstrativo ou proprio_autorizado), metrica (ctr ou conversao_por_clique), observacoes. Cada linha contém origem_id, produto_id, canal, campanha_id, contexto_id, dia, valor, expostos, eventos, natureza, unidade eventos_unicos_por_dia. Para CTR, expostos=impressões e eventos=cliques; para conversão, expostos=cliques e eventos=conversões. Denominadores declarados pelo produtor, não verificados contra a fonte. Pares por campanha/contexto/dia; origem idempotente, conflitos rejeitados, pares incompletos excluídos e contados, zero real preservado. Média de diferenças pareadas em pp e taxas agregadas descritivas. E2 somente quando pelo menos cinco pares em duas campanhas e todos favorecem o mesmo lado (heurística conservadora de triagem, não inferência nem prova de independência). Nenhum p-valor ou vencedor é produzido. O modo aula não exporta ou registra o relatório na rede; CLI demonstração calcula sem registro. Relatório JSON com hash, limites e recomendação de experimento; compatibilidade externa ainda não homologada.
Execução: python -m app ; botão Padrões — exemplo; para dados próprios, importar JSON autorizado e desmarcar Modo Aula. CLI: python -m app --entrada arquivo.json. Testes: python -m unittest discover -s tests -v. Não importar PII, credenciais ou dados de clientes brutos.

## 8. Integração do ecossistema
Marketron coordena; Pesquisador, Criador e Publicador fornecem contexto, criativos e publicações; CMP e VA fornecem métricas autorizadas e agregadas; MRC/MRCF (MCRF no inventário) padrões; OTA/OCROTA/CIS visão e interface; VID&A, ORFEU, FOTON multimídia; RIP Studio automação; MNEMOS memória; HEUREKA ciência; ONÍRIA simulação; GÊNESIS alternativas; CERBERUS validação; Arquiteto Infinity opcional. Adaptadores versionados e opcionais: não assumir que motores internos existem ou já interoperam. Exportação AnalysisReport, ABReport, PatternReport e futuro RecipeFeedback. Não alterar contratos antigos sem regressão.

## 9. Etapas e aceite
1. Preservar baseline e documentação; validar nova comparação em CI. 2. Migrar dados incrementalmente: DuckDB/Polars opcionais, SQLite preservado, importação CSV/JSON com deduplicação e rollback. 3. Evoluir interface a partir do protótipo visual: gráficos ECharts, 25 bancadas, projetos isolados. 4. Conectores autorizados Umami/Matomo/PostHog/CMP/VA; funções sem rede continuam. 5. Laboratório estatístico e A/B com planejamento prévio, ajuste Holm, métodos apropriados e resultados inconclusivos. 6. Extração automática de características multimídia; padrões e memória. 7. Modelagem MMM e otimização sob condições adequadas, simulações e limites. 8. Aprendizado incremental, drift e testes fora da amostra. 9. Relatórios, integrações, segurança e modo aula. 10. PTSA, testes de carga, regressão, acessibilidade e Windows limpo; instalador EXE/MSI único que detecta instalação, preserva dados e permite rollback; releases com hashes e capturas reais. 
Critérios: não duplicar eventos; rejeitar contexto/unidade incompatíveis; ausência diferente de zero; não registrar aula; reproduzir contas independentes; preservar CLI e contratos; bloquear promoção indevida de evidência; não alterar campanhas; medir latência/memória; testar instalação/reparo/atualização/rollback. Meta de operação em computador com 32 GB RAM e GPU 12 GB, sem exigir GPU no núcleo. Requisitos mínimos serão medidos. Não declarar conclusão antes da homologação.

## 10. Estado
Publicado nesta etapa: módulo de comparação, integração ao motor/GUI/CLI, testes de unidade adicionados, documentação. Pendente: executar e confirmar regressão completa, migração da interface HTML, auditoria de licenças, integração de motores externos e internos, persistência analítica multi-projetos, 25 bancadas completas, capturas da nova execução, instalador e release Windows. A referência normativa é https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/main/PROTOCOLO.md e PTSA_PROTOCOLO_V1.0.md. A documentação anterior deve ser conservada; versões e evidências reais são distintas de planejamento.


Documento espelhado do projeto: https://github.com/douglascorreacavasso/Analista-de-Marketing/blob/main/documentos/ARQUITETURA-AMPLIADA.md ; revisão de fonte 4f802f764114a23504ca8aab7467aac0d047900c.


## Evidência posterior de CI — 17/12/2026
Execução GitHub Actions **50089482946**, commit `a6c205c19c5650e352cc0945cfad68768027383b`: jobs Ubuntu e Windows concluídos com sucesso. Logs consultados: **20 testes aprovados em cada sistema**, incluindo os nove novos de padrões; compileall e python -m app --autoteste concluídos. Evidência: https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50089482946 . Isto confirma regressão automatizada nessa revisão, não teste visual da GUI, instalador, homologação integral PTSA ou execução com dados reais. O clone local não pôde ser realizado devido à resolução DNS do ambiente; a publicação foi feita pela conexão GitHub e verificada por leitura de volta.


# Rodada V0.6.0 candidata — Central de campanhas e previsão
17/12/2026 — continuidade da versão existente, sem substituição dos motores anteriores.

## Entregas
- app/armazem.py: SQLite separado (campanhas.sqlite), projetos nomeados, persistência local, importação CSV UTF-8 de até 8 MiB e 10000 linhas, validação antes da transação, chave por projeto/fonte/origem, rejeição de sobreposição por campanha/produto/canal/variante/dia, rollback integral, filtros, totais e cobertura.
- app/painel.py: janela desktop com projetos, seleção de período/canal/campanha, cinco KPIs, gráfico de cliques das últimas 30 datas observadas, tabela (até 1000 linhas mostradas) e exportação JSON de todos os registros filtrados em resumo agregado. Modo Aula deve ser desmarcado para abrir a base própria. Importação exige confirmação de dados agregados autorizados. Sem rede.
- app/previsao.py: ForecastReport de 1–30 dias, métodos último valor, média móvel de sete dias e mesmo dia da semana; comparação por MAE em backtest cronológico de 14 dias, mínimo de 28 dias consecutivos completos. Dados incompletos impedem a previsão; erro de seleção de modelo, não avaliação independente nem intervalo probabilístico. Painel prevê sete dias somente com escopo explícito e cobertura dos contextos observados.
- Mantidos indicadores, A/B, PatternReport, rede de experiências, dados anteriores, modo aula e exportação sem sobrescrita. Nova versão de interface 0.6.0 candidata; não é release homologada.

## Uso
Python 3.10+ com Tkinter. Executar `python -m app`, desmarcar Modo Aula, clicar Central de campanhas, criar projeto e importar CSV próprio. Cabeçalho obrigatório (ordem livre):
```csv
fonte,origem_id,campanha,produto_id,canal,variante_id,dia,unidade,impressoes,cliques,conversoes
```
Uma linha por campanha/produto/canal/variante/dia; unidade eventos_unicos_por_dia; valores inteiros, campo vazio desconhecido, zero explícito válido. Origem estável; um novo arquivo com mesma chave e valores diferentes é rejeitado. Dados fictícios não entram no banco próprio. A declaração de autorização não prova origem nem cobertura; validar fonte. As somas do painel referem-se às linhas presentes, não garantem janela completa nem usuários únicos entre dias/canais. Não usar para atribuição causal.
Filtro exato de canal/campanha e datas ISO. Exportar resumo gera CampaignSummary sem sobrescrever arquivo existente. Prever 7 dias exige ambos os limites de data, canal e campanha, até 366 dias; datas ausentes ou contexto variável invalidam a previsão. CLI existente recebe JSON tipo prever_cliques com natureza, escopo, horizonte e observacoes (dia, cliques). Dados demonstrativos dessa operação não são gravados.

## Validação e limites
Testes unitários adicionados: dez do armazém e sete da previsão. Execução CI da central (commit 45324a2f48b97e05e1bce854652be6f17b19b76d) concluída com sucesso: https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50114760685. Execução da previsão e integração final: https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50115008993 (resultado a verificar). Não há ainda capturas de execução da nova GUI, homologação de instalador, integração real DuckDB/Polars/ECharts, MMM, extração multimídia, aprendizado incremental ou validação de dados reais. DNS impediu clone local; publicação via conector GitHub. SQLite preservado para evitar regressão. A arquitetura de 80 capacidades e 25 bancadas continua sendo alvo, não produto concluído. Seguir PTSA, testar migração, UI, instalação, rollback e licenças antes de release.

Fonte: https://github.com/douglascorreacavasso/Analista-de-Marketing/blob/main/documentos/RODADA-V060.md

## Continuidade da mesma V0.6.0 — memória, distribuição e evidências
- Memória empírica (app/memoria.py e app/painel_memoria.py): seleciona projeto; importa lotes JSON do contrato comparar_padroes apenas declarados próprios autorizados; registra observações em tabela separada no mesmo campanhas.sqlite; rejeita conflitos e sobreposição; reimportação idempotente; catálogo por produto, canal, atributo, métrica e valor. A análise reconsulta as observações dentro do período e aplica o motor de padrões existente. Não agrega relatórios sobrepostos, não apaga contraexemplos e não eleva automaticamente evidência acima de E2. Ainda não é treinamento incremental de modelo nem reconhecimento automático de imagem. Na central, clique Memória; importe um lote autorizado, preencha escopo e valores A/B e reavalie. Exportação JSON inclui o escopo do projeto.
- Regressão: execução https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50115520037 (commit 7afdf535e9706662031eacb6e93e9b5a798c3dd6): 43 testes aprovados em Windows e Ubuntu, 86 execuções; 23 novos testes por sistema nesta rodada (10 armazém, 7 previsão, 6 memória). Compileall e autoteste também aprovados.
- Evidências: execução https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50116029884 concluída com sucesso; artefato https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50116029884/artifacts/17145695776 contém duas capturas reais das novas janelas em ambiente virtual Linux com base sintética descartável. Não é teste visual completo de todas as 25 bancadas nem homologação Windows da GUI.
- Distribuição: empacotamento/launcher.py, installer/Analista.iss, workflow instalador-candidato.yml. PyInstaller + Inno Setup, instalador único Windows x64 por usuário, identidade existente e pasta de dados separada. CI de compilação e instalação/reinstalação candidata: https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50116023033 (verificar resultado/artefato). Não é release oficial. Reparo, migração de versões reais, rollback, assinatura, teste manual em Windows limpo e PTSA integral continuam exigidos.
- index.html atualizado como vitrine responsiva PT/EN: download/release e evidências sem simular app web. Links de execução da CI são evidências/artefatos temporários, não download permanente. 

## Instalador candidato compilado e validado em CI
Execução https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50116023033 concluída com sucesso. PyInstaller e Inno Setup compilaram o EXE; instalação silenciosa em runner Windows, autoteste do executável, reinstalação da mesma versão, preservação de arquivo sentinela no diretório de dados e novo autoteste passaram. Artefato ZIP de 10.357.859 bytes, contém EXE único e SHA256SUMS.txt: https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50116023033/artifacts/17142594924 . Artefato temporário do Actions, não release oficial nem homologação integral de atualização entre versões/rollback/GUI Windows.


# Rodada 1/5 — V0.7.0 candidata
Base preservada: V0.6, SQLite, Tkinter, PyInstaller e Inno Setup. Sem migração dos dados. Autor: Douglas Corrêa Cavasso. 17/12/2026.

## Integrações reais
- DuckDB 1.2.2 + Polars 1.27.1 + Arrow 19.0.1: app/analitica.py lê as linhas filtradas pelo SQLite canônico, transforma três colunas em Polars/Arrow e agrega SUM/COUNT em DuckDB em memória. Cobertura, nulos e zero conservados; equivalência com resumo antigo testada. Não usa extensão SQLite que exigiria download em runtime. Falta de dependência/erro retorna SQLite/Python; ANALISTA_MOTOR=sqlite força fallback. O filtro e materialização de linhas permanecem no SQLite/Python; não reivindicar aceleração geral.
- ECharts 5.6.0: app/dashboard_html.py exporta HTML autoportante de campanha filtrada com três séries, zoom, tooltip e tabela. JS embutido de asset local do npm, sem CDN; fallback HTML tabular. Instalação por fonte: npm install --no-save --ignore-scripts echarts@5.6.0. O workflow de instalador copia o asset e a licença. Não é webview interna.
- River 0.22.0: app/incremental.py usa stats.Mean.update/get e metrics.MAE, por atributo/valor, agregando um resultado por dia. Cada lote novo reconsulta e reconstrói cronologicamente o estado a partir das observações persistentes e deduplicadas; importação atrasada é reprocessada na ordem de data. Prever antes de aprender, exibir MAE em pontos percentuais e baseline do último dia. Sem pickle e sem estado persistido fora da base. Modelo simples, não garante superioridade nem identifica causalidade. Fallback média incremental Python. Dados demonstrativos não são gravados na memória real.
- PyMC-Marketing 0.12.0: app/mmm_poc.py executa MMM real sobre 80 semanas sintéticas, dois canais, GeometricAdstock(l_max=4) e LogisticSaturation, dois chains de 100 draws e 150 tune. Escolhido por API Python compatível com a arquitetura existente e execução CPU local; evita introduzir TensorFlow do Meridian nesta rodada. Dependências pesadas em requirements-mmm.txt, não embutidas no EXE. Executar em ambiente Python separado: python -m pip install -r requirements-mmm.txt; python -m app.mmm_poc --saida mmm-poc.json. Se indisponível, núcleo desktop continua operacional. Não é MMM para dados reais nem recomendação de orçamento.
- Dependências: python -m pip install -r requirements-analytics.txt para fontes; instalador candidato inclui motores opcionais e ECharts, ainda sujeito a teste de empacotamento. Sem dependência de internet em runtime após instalação. Licenças/transitivas e SBOM ainda exigem revisão completa.

## Evidências medidas
CI: https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50123477746 .
Benchmark end-to-end, dados sintéticos, uma execução de aquecimento + cinco medições, mediana em ms. Inclui consulta SQLite/materialização em ambos os caminhos. Resultados equivalentes:
| SO | Linhas | SQLite/Python | DuckDB+Polars | razão baseline/novo |
|---|---:|---:|---:|---:|
| Windows | 10000 | 35.924 | 40.846 | 0.879 |
| Windows | 100000 | 373.103 | 376.243 | 0.992 |
| Ubuntu | 10000 | 46.368 | 52.248 | 0.887 |
| Ubuntu | 100000 | 506.443 | 498.136 | 1.017 |
Não houve ganho relevante geral: conversão e materialização custam tempo; manter baseline e otimizar consultas colunares de grande volume antes de prometer aceleração. Primeiro benchmark Windows falhou por conexão SQLite aberta no gerador temporário (WinError 32); fechamento explícito corrigiu e ambos os jobs analíticos passaram.
River: 240 observações sintéticas (120 dias, dois valores), 238 previsões avaliadas, MAE 1.7878059279 p.p.; baseline último dia 1.7142857143 p.p. River ficou pior neste corpus. Previsões finais A=12.975%, B=17.975%. Não extrapolar para dados próprios.
PoC MMM inicial Linux: https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50122941161 . 50.541 s de fit, 0 divergências; adstock search 0.384, social 0.227 (valores geradores 0.4 e 0.2); R-hat dos seis parâmetros reportados 1.00–1.02, amostragem curta e ESS limitado. Não alegar convergência integral. Segunda execução em Windows/Ubuntu sem C++ na CI acima; resultado separado a conferir.
Regressão com dependências analíticas: 49/49 testes Windows e 49/49 Ubuntu. ECharts navegador: https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50123629896 . Instalador, upgrade V0.6→V0.7 e rollback manual pelo instalador antigo: https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50123621489 . Não afirmar aprovação desses jobs antes de confirmar.

## Auditoria das 25 bancadas (escopo integral da arquitetura)
Nenhuma declarada 100% homologada nesta revisão; 15 com alguma função parcial, 10 ainda sem bancada funcional no escopo correspondente.
| Nº | Bancada | Estado e limite |
|---:|---|---|
| 01 | Comando | Parcial: KPIs e gráfico; falta hub completo |
| 02 | Importação | Parcial: CSV/JSON; faltam bancos e APIs |
| 03 | Explorador | Parcial: tabela, filtros e motor agregado; faltam consultas avançadas |
| 04 | Campanhas | Parcial: projetos, indicadores, HTML; faltam custos e atribuição |
| 05 | Concorrentes | Pendente |
| 06 | Fotografias | Pendente |
| 07 | Vídeos | Pendente |
| 08 | Textos | Pendente |
| 09 | Públicos | Pendente |
| 10 | Comportamento | Pendente |
| 11 | Conversões | Parcial: contagens e taxas, falta VA e receita |
| 12 | Funis | Parcial: etapas básicas, falta eventos e abandono |
| 13 | Estatística | Parcial: proporções e padrões, falta laboratório avançado |
| 14 | Causal | Pendente |
| 15 | A/B | Parcial: dois grupos, falta planejamento bloqueado/múltiplos testes |
| 16 | Previsão | Parcial: baselines e River; falta avaliação avançada |
| 17 | Simulador de campanhas | Pendente |
| 18 | Orçamento | Pendente: MMM PoC não otimiza orçamento |
| 19 | Aprendizado | Parcial: memória e River; falta modelos especializados |
| 20 | Rede de padrões | Pendente: não há grafo visual |
| 21 | Recomendações | Parcial: sugestões conservadoras, sem decisão completa |
| 22 | Relatórios | Parcial: JSON e HTML local; falta editor/exportações avançadas |
| 23 | Integrações | Parcial: contratos/exportação; falta conectores Marketron |
| 24 | Validação | Parcial: validação de dados, testes CI; falta homologação PTSA |
| 25 | Modo aula | Parcial: exemplos isolados; falta tutorial completo |
As 80 capacidades permanecem inventário-alvo, não módulos concluídos. Próxima prioridade: integração MARKETRON (contratos, ingestão agregada CMP/VA e retorno versionado de PatternReport/ForecastReport, teste ponta a ponta sem dados pessoais), seguida de otimização colunar e bancadas especializadas.

Fonte: https://github.com/douglascorreacavasso/Analista-de-Marketing/blob/main/documentos/RODADA-V070.md

## Confirmação ECharts offline
Job 154552056167, execução 50123629896: navegador real em modo offline renderizou três séries ECharts, canvas presente, zero erros JavaScript e zero requisições HTTP/HTTPS. Artefato com HTML autoportante e PNG de execução sintética: https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50123629896/artifacts/17148927322 . Os benchmarks Windows e Ubuntu estão disponíveis na execução 50123477746, artefatos 17149795545 e 17149011069. 

## Gate de distribuição V0.7 — ocorrência e correção
A execução 50123621489 compilou o EXE e o instalador e chegou ao autoteste integrado após instalação V0.6, upgrade e reinstalação V0.7, mas o gate dos motores opcionais no EXE falhou. Não houve artefato V0.7 liberado; rollback não chegou a executar nesse job. A causa específica não apareceu no log original. Foram acrescentados diagnósticos, metadados de dependências e typing_extensions ao empacotamento; novo gate executa rollback antes da verificação dos motores. Commit d41b94316f6a1ee24cb4ff9bafcf7c7aac8842dc; execução https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50124523766 . Teste independente de compatibilidade do banco (código V0.6→V0.7, gravação adicional e leitura V0.6) em .github/workflows/compatibilidade-v07.yml, commit 8ba781d364e265cd6aeee2a4c87c6049ef800b59. Preservar o instalador V0.6 como baseline até gate V0.7 aprovado; não confundir compatibilidade de fonte com rollback do EXE.