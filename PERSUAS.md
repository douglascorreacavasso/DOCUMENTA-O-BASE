# PERSUAS — Laboratório de Eficiência Comercial

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV81%20-%20PERSUAS/INV81-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20PERSUAS.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV81 - PERSUAS](imagens-dos-programas/INV81%20-%20PERSUAS/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (P geométrico com trajetória ascendente, arco e ponto de evidência) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.

**Autor e idealizador: Douglas Corrêa Cavasso.** Registro 17/12/2026. Prioridade alta. Aplicativo desktop Windows, local-first. Versão local 0.4.0 pré-alfa. Repositório pretendido: PERSUAS-Eficiencia-Comercial; consulta retornou 404, criação não disponível no conector. Código e release não publicados. Documento central inicial, numeração a harmonizar.

## Objetivo e diferenciação
Investigar características de campanhas, imagens, textos, vídeos, ofertas, formatos, canais e períodos associadas a melhores resultados; formular hipóteses, realizar experimentos, avaliar causalidade quando o desenho permitir, preservar evidência e propor melhorias. Marketron produz/distribui; PERSUAS avalia; Mercúrio investiga mercados; VA acompanha vendas; MRC preserva padrões. Não gastar nem disparar campanhas automaticamente. Priorizar margem, qualidade e experiência, sem exploração de vulnerabilidades, segmentação sensível ou práticas enganosas.

## Identidade visual
Mimetismo estrutural próprio de Matomo (referência principal), Apache Superset, GrowthBook, jamovi e Orange; nenhuma cópia de código desses produtos nesta fase. Ícone P geométrico com trajetória ascendente, arco e ponto de evidência (SVG/PNG/ICO locais). Paleta: #0B181D fundo, #14282D painel, #1C3439 cartão, #EFCA80 ouro, #69E3B7 esmeralda, #E9F2EF texto e #A4BCB9 secundário. Tkinter atual; PySide6, vidro real, DPI e WCAG a homologar.

## 27 bancadas
|Nº|Estação|Estado local|
|---|---|---|
|01|Central|KPIs, filtros, comparação|
|02|Importação|CSV, lotes, SQLite|
|03|Imagens|Pillow, atributos|
|04|Textos|Contagem e diversidade|
|05|Vídeos|FFprobe, metadados|
|06|Cores|Paleta e luminância|
|07|Composição|Ficha de planejamento|
|08|Ofertas|Simulação de margem|
|09|Produtos|Comparação inicial por campanha|
|10|Canais|Ranking e indicadores|
|11|Temporal|Séries e recortes|
|12|Públicos|Plano de coorte agregada|
|13|A/B|Amostra, teste aproximado, Fisher, SRM, Newcombe-Wilson e Holm|
|14|Causalidade|Ficha; motor pendente|
|15|Correlações|Pearson/Spearman descritivos|
|16|Previsões|3 referências walk-forward por MAE|
|17|Orçamento|Cenário manual|
|18|Hipóteses|Registro de protocolo|
|19|Eficiência|KPIs e comparação|
|20|Combinações|Fatorial 2^k|
|21|Evolução|Plano de aprendizado|
|22|Memória|SQLite, notas, resultados|
|23|Grafo|Ficha; motor pendente|
|24|Integrações|Inventário; conectores pendentes|
|25|Relatórios|JSON integral/filtrado|
|26|Modo aula|Conteúdo inicial|
|27|Validação|Integridade e cobertura|

## Tecnologias e referências
Candidatas (auditar licença, manutenção, compatibilidade, versão e distribuição):
- BI/UI: Matomo, Superset, Metabase, Umami, PostHog, GrowthBook, ECharts; KNIME, Orange, jamovi, JASP como referências.
- MMM: [Meridian](https://github.com/google/meridian), PyMC-Marketing, Meta Robyn, com comparação e calibragem experimental.
- Causalidade: [DoWhy](https://github.com/py-why/dowhy), EconML, CausalML, CausalImpact, CausalPy, CausalTune, GeoLift, GeoX.
- Estatística: [SciPy](https://docs.scipy.org/doc/scipy/reference/stats.html) (adaptador funcional atual), Statsmodels; NIST DOE e Microsoft Research SRM.
- Aprendizado/otimização: [River](https://github.com/online-ml/river), Optuna, Nevergrad, OR-Tools, MLflow, Evidently, SHAP.
- Multimídia: OpenCV, Pillow (atual), FFmpeg/FFprobe (atual), Tesseract, Sentence Transformers.
- Dados e validação: SQLite (atual), DuckDB, Polars, Arrow/Parquet, NetworkX, Pytest, Hypothesis; testes atuais unittest.
- Fora do GitHub: KNIME, Orange, jamovi, JASP, R Project, CRAN CausalImpact/fixest/ExperimentalDesign, NIST DOE, IAB incrementalidade, documentação Matomo/Meridian, Microsoft Research, Google Analytics Data API, Google Ads API, W3C WCAG e ANPD/LGPD. APIs futuras apenas com autorização, acesso de leitura e minimização. Não confundir referências com licenças de código.

## Fluxo
```mermaid
flowchart TD
 A[Marketron / VA / importação] --> B[Validação e origem]
 B --> C[SQLite e snapshot]
 C --> D[Extrair atributos]
 D --> E[Hipótese e desenho]
 E --> F[Estatística / causalidade / previsão / MMM]
 F --> G{Evidência suficiente?}
 G -- Não --> E
 G -- Sim --> H[Memória e validação]
 H --> I[Simular e otimizar]
 I --> J[Recomendar com incerteza]
 J --> K[Aprovação humana]
 K --> A
```
UI → serviço → dados → atributos → experimentos → motores isolados → diagnóstico → memória → otimização → recomendação. SQLite atual; DuckDB/Parquet alvo. Workers Python/SciPy, TensorFlow/Meridian, PyMC, R/Robyn, multimídia isolados com limites e cancelamento; CPU padrão, GPU opcional, MMM sequencial por padrão para 32 GB RAM. Contratos versionados, snapshot e hash; não misturar atribuição e efeito incremental. Sem dados: planejar; poucos dados: descrever/testar; histórico adequado: validar modelos avançados.

## Dados, integração, evidência
CSV UTF-8: date,campaign,channel,variant,impressions,clicks,conversions,spend,revenue; datas ISO, BRL, funil pós-clique, real e sintético separados. Alvo: projeto/criativo, origem, moeda, fuso, unidade, geo agregado, margem/devoluções, janela de atribuição. JSON alvo: schema_version, run_id, snapshot_sha256, origin, engine/version, estimand, metric, estimate, interval, assumptions, diagnostics, limitations, evidence_grade, approval_status. Integrações futuras Marketron (campanhas/recomendações), VA (vendas), MRC/MRCF (padrões), Mercúrio (contexto), CIS/OTA/OCROTA/ORFEU/VID&A (atributos), MNEMOS (aprendizado), HEUREKA (hipóteses), ONÍRIA (simulação), ATLAS (otimização), CERBERUS (validação), RIP Studio (automação). Nenhum conector operacional nesta versão.
E0 hipótese/sintético; E1 descrição; E2 associação; E3 previsão validada não causal; E4 estimativa observacional sob premissas; E5 experimento válido; E6 replicação. Atestação manual não comprova randomização. SRM p<0,01 bloqueia inferência; ICs individuais não simultâneos; Holm inclui testes bloqueados; correlações diárias sem p devido à dependência temporal. Privacidade: dados agregados, sem identificadores, sem rede/telemetria padrão, credenciais fora dos logs, retenção e backup controlados.

## Desenvolvimento verificado
Rodadas 01–03: pré-alfa, identidade, 27 telas, atributos multimídia, painel, filtros e experimentação inicial. Rodada 04: módulo experiments.py e SciPy opcional, Fisher bilateral, SRM binomial exato, Wilson/Newcombe, Holm e matriz de dez pares Pearson/Spearman. 51/51 testes automatizados aprovados em Linux (40 anteriores + 11 novos), SciPy 1.17.0. Teste gráfico Linux/Xvfb: 27 telas renderizadas, operações A/B exato, Holm e matriz executadas e registradas, sem erro de callback observado. Capturas e código permanecem no pacote local. Não houve homologação Windows nem mesclagem direta do código Matomo. Motores Meridian, DoWhy, River, GrowthBook e Robyn ainda não integrados.

## Roteiro
1. Fundação/identidade e painel (01–03); estatística (04 atual).
2. Criativos e ligação atributo–resultado; GrowthBook e pré-registro.
3. DoWhy/contrafactuais e refutações; Meridian/Robyn/PyMC, calibragem e holdout.
4. River, deriva, avaliação antes de treino, rollback; grafo e memória viva; otimização sob restrições.
5. Integrações autorizadas e contratos; segurança, licenças, acessibilidade e testes de estresse.
6. Protocolo Universal/PTSA, index raiz como vitrine desktop, capturas reais, documentação, instalador Windows único, atualização/reparo/backup/rollback e release assinado. Homologação limpa antes de declarar finalizado.
Referências normativas: [PROTOCOLO](PROTOCOLO.md), [PTSA](PTSA_PROTOCOLO_V1.0.md). Conformidade integral pendente. A autorização de publicação foi dada em 17/12/2026; a indisponibilidade da criação de repositório pelo conector impede a publicação do código. Nenhum link de download fictício.


## Rodada 05 — 0.5.0 pré-alfa local (17/12/2026)
Continuidade efetiva do pacote 0.4.0. Novos módulos creative.py, advanced.py e exchange.py; preservados banco, identidade e 27 bancadas. OpenCV/Pillow: atributos visuais, Canny, saturação, entropia, grade 3×3; texto: atributos heurísticos e hash; FFmpeg/NumPy: amostragem de 1 quadro/s por até 60 s, mudanças candidatas. Vínculo declarado imagem–campanha/canal/variante/período, cobertura e hash do snapshot. Contraste diferenças-em-diferenças descritivo E2 com placebo descritivo, sem inferência causal ou IC. EWMA incremental com validação e teste cronológicos separados (não River, sem promoção/persistência). SciPy linprog: otimização de cenário hipotético com limites e coeficientes informados; sem autorização de gasto. NetworkX: grafo de proveniência (não causal), prévia de 40 nós e JSON completo. Coortes agregadas com supressão abaixo de 100 unidades; não garante anonimato. Intercâmbio por arquivo JSON persuas.campaign.v1/persuas.analysis.v1, fonte declarada Marketron/VA/MRC; nenhuma API ativa ou interoperabilidade real comprovada. Backup SQLite exclusivo verificado e hash; restauração manual.
Testes reais: 75/75 unitários aprovados (51 anteriores + 24 novos), 27/27 telas capturadas, novos fluxos gráficos executados e registrados sem erro de callback observado, Linux/Python 3.13.5/Xvfb; OpenCV 4.13.0, NumPy 2.3.5, SciPy 1.17.0, NetworkX 3.6.1 e Pillow 12.3.0. ZIP local validado. Dados sintéticos. Não homologado em Windows, sem instalador/release. Ainda pendentes Meridian, Robyn, PyMC-Marketing, GrowthBook, DoWhy, River, validação causal, aprendizado persistente, conectores reais, auditoria de licenças e PTSA, sandbox de multimídia, acessibilidade, vidro real e homologação. Repositório próprio novamente retornou 404; criação indisponível no conector atual. Sem publicação de código no repositório próprio.


## Rodada 06 — 0.6.0 (Rodada 1/5)
Resultados sintéticos: 89/89 testes unitários aprovados (75 antigos + 14 novos); 27/27 telas renderizadas em Linux/Xvfb, novos fluxos gravados. A/B: 400/4000 vs 520/4000, diferença 0,03, p=0,0000297559721, SRM p=1, IC Newcombe ajustado [0,0140215,0,0460029]; posterior Monte Carlo 12000/12000 acima de zero, não certeza absoluta. Guardrail satisfação: 3600/4000 vs 3620/4000, diferença 0,005, limite -0,025, IC [-0,009888,0,019895], passou; decisão candidate_review, não aprovação de campanha. Causal: n=1600, verdade 5, ingênuo 10,21385, ajustado 5,14416, média 60 placebos 0,00403. Online: 336 linhas treinadas, 330 avaliadas, 6 cold starts; MAE 0,0364508 (3,64508 pontos percentuais). Tudo E0 sintético. Sem homologação Windows, SDK oficial, River, DoWhy, Meridian, Robyn, PyMC-Marketing ou licença integral homologada.


Código incremental: [pasta provisória](projetos/PERSUAS/v0.6.0/README.md). Módulo e patch publicados nesta atualização; ZIP integral local; repositório próprio ainda 404.
