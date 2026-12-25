# CROMAVÉU Studio — candidata R461B, quatro fábricas + rotas certificadas

**Estado: candidata isolada, não promovida.** Não altera as telas, CSS, assets, animações aprovadas, referências, executável estável, histórico ou os pesos neurais da instalação. A avaliação local roda em uma bancada separada. Não é uma homologação estética geral nem de todos os menus, animações ou conversões de aplicações.

## Linhagem e escopo
- Base própria publicada: `CROMAVEU/R4` em `729ab4ed8bd2c3abbc4675ae1059b51942015ba1`; contraparte local R0.51/R4. Quatro arquivos fundamentais (`redesign.py`, `visual_pulse.py`, `infer.py`, `model_config.json`) correspondem aos blobs publicados após normalização CRLF/LF. A árvore privada original não foi substituída.
- Contrato portátil PLAYER R461: DOCUMENTA-O-BASE `c3be6adefb425d887b31b18280c29683b2a52a52`. Foram usadas sete fontes nativas das quatro fábricas, com SHA-256 **e** Git blob verificados. A semântica de jogo, pesos e receitas PLAYER não foram transplantados.
- Operação tipada específica: preparar uma composição estética HTML sintética limitada, verificando contraste de texto/superfície, DOM e rota semântica. O adaptador usa `VisualPulse.plan`, `redesign.SafePage/recipes/document` e inferência R2 reais. Guardião explícito continua soberano; pedidos de preservar exatamente paleta, identidade ou estrutura fora deste escopo são recusados, não alterados.
- Preflight: metacognição escolher/validar → regra nativa de autorização com quatro valores (desconhecido não vira falso) → fórmula de contraste compilada e métricas quando aplicável → grafo de receita nativo. Link versionado e persistido antes de execução. Final: conformidade de passos nativos → regra final → metacognição validate/assertion ou reflect. Falha não registra evidência positiva no grafo.
- Rotas por pesos do grafo real (custo positivo inteiro), com Dijkstra, certificado de distância por desigualdades de Bellman e reconstrução lexicográfica canônica. Cache só para grafo/revisão/origem/destino idênticos; valida certificado e conteúdo do preflight persistido. Execução repetida gera nova prova de trabalho nativo; reabertura do mesmo ID retoma auditoria, não o trabalho. Coordenadas 3D aprendidas por SVD de arestas e sucessos do **treino** apenas, utilizadas para ranquear vizinhos, nunca para substituir o algoritmo exato.
- O R2 consultivo usa pesos efetivos `15e7545967e7a0e70442ab6fc09f59027089504ac8332293de702df6894d77d0`, conferidos antes/depois, sem alteração/promoção. Banco histórico privado copiado localmente (119 nós/177 arestas/33 jobs antigos, todas as linhas históricas verificadas idênticas). Nenhum dado de mídia, referência, peso ou banco privado é publicado.

## Provas verificadas (Windows, fonte local)
| Prova | Resultado |
| --- | --- |
| Oráculo independente DOM, contraste e rota Bellman-Ford | 45/45: 12 treino, 6 dev, 12 novos holdouts, 15 negativos |
| Repetição holdout, prévia exatamente igual e nova execução nativa | 12/12 |
| Restart/idempotência, rejeição de ID conflitante, holdout fora do treino, adulteração do certificado e preflight | 7/7 |
| Regressão original JavaScript R0.51 | 96/96 |
| Edge headless real, seis documentos nativos × duas larguras (390/1000) | 12/12 |
| Latência de ponta a ponta holdout cold p50/p95 | 709,17 / 1054,34 ms |
| Latência de ponta a ponta holdout warm p50/p95 | 425,08 / 875,88 ms |
| Redução observada warm contra cold da **mesma candidata** | p50 40,1%, p95 16,9% (n=12, teste limitado; não garante ganho universal) |
| Intenção neural consultiva versus lexical nos holdouts | 5/12 versus 5/12: **empate**, sem ganho de inteligência comprovado |
| Evidência positiva de casos negativos; vazamento dev/holdout ao treino 3D | 0; 0 |
| Avaliação local via `demo.py` | aprovada, contraste 12,8255, rota 4 nós; launcher independente |

A rodada A preliminar (45/45) foi mantida isolada; B reforçou certificado de rota/preflight e repetiu com famílias de holdout diferentes. Nenhum ganho estético subjetivo, clonagem pixel a pixel, processamento de áudio/voz, mudança de animação ou integração geral foi alegado. Sem promoção estável.

## Execução
Apenas snapshot de avaliação local. Requer Python com numpy/scikit-learn, Pillow, Playwright e Edge para QA, a cópia autorizada do CROMAVÉU R0.51/R4, o banco local autorizado e os checkouts das quatro fábricas. O script `prepare_local.py` exige um diretório de saída **novo**, confere fontes antes de copiar, não altera a instalação. Pesos e base privada não fazem parte desta publicação.

```
python prepare_local.py --native-candidate <pasta-candidate> --graph-db <visual-design-pulses.sqlite-autorizado> --factory-repos-root <repos-locais> --output <nova-bancada>
cd <nova-bancada>
python -B benchmark.py
python -B browser_verify.py
python -B demo.py
```
No Windows, `LAUNCH-R461B-QA.cmd` executa somente o demonstrador da bancada. Não é substituição do executável principal. A prévia HTML é sintética e salva localmente; nenhuma comunicação externa.

O relatório congelado do benchmark, manifestos de fonte, prova de browser e preservação registram o que foi avaliado. Faltam integração da nova bancada na IU de produção, prova visual em telas reais autorizadas, qualidade estética independente e aval do Douglas antes de qualquer promoção.

