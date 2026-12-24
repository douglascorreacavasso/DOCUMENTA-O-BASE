# EMOTION R23 — protocolo cego por origem e lacre de hipótese

24/12/2026. Adendo de documentação do projeto EMOTION, preservando R22 e `16 - EMOTION.docx`. [Candidato R23 e provas](https://github.com/douglascorreacavasso/EMOTION/tree/c1d2b3b68dbfaaa26905665b13e2880d7c447f13/experiences/r23-blind-evaluation-gate).

- Referência independente declarada, divisão desenvolvimento/reserva por SHA e grupo de origem, critérios e denominadores congelados antes da hipótese.
- Hipótese com hashes declarados, reserva sem rótulos, previsões alinhadas e lacradas uma vez; avaliação única por sessão. Próxima rodada exige origem não exposta. Feedback editorial não entra na referência, métricas nem treinamento.
- Proposta geométrica é separada de identidade confirmada; sem identidade positiva prevista não se aceita orientação. O gate calcula cobertura, erros e taxas de abstenção, sem meta de olhar ocular imaginada.
- 18/18 casos dirigidos; 32/32 cenários adversos sintéticos e 8/8 positivos (40 cenários, 555 linhas de reserva). Quatro positivos no limite exato de 75% de orientação. Os 32 adversos corretamente falharam o critério declarado; o gate técnico passou as verificações, não o detector de vídeo. 5/5 arquivos publicados e conferidos integralmente; 318 blobs anteriores intactos.
- R22 em browser real ainda bloqueado: executável Chromium ausente, servidor efêmero em loopback inacessível pelo navegador cloud (ERR_CONNECTION_REFUSED), sem alteração do PC. Pesquisa de metadados na nuvem/Library não identificou nova sequência de vídeo autorizada além dos artefatos da R21; nenhum dos 69 instantes foi reutilizado. Não inventamos ground truth.

Este módulo não comprova independência de anotação nem execução do preditor, apenas declarações, digests e integridade do fluxo em memória. Persistência da exposição entre processos, nova fonte autorizada inédita com referência anterior à previsão, browser funcional e integração UI permanecem pendentes. Não há treino, homologação visual, promoção ou mudança de instalação.
