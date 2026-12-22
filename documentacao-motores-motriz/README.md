# MOTRIZ — acervo de documentos dos motores

Complemento do [registro 61](../atualizacoes/2026-12-22/61-MOTRIZ-MOTORES-GERADOS.md) e da [consolidação](../atualizacoes/2026-12-22/PORTFOLIO-INTEGRACOES.md). A coleção separa **quatro Word históricos originais** de **20 Word reemitidos pelo gerador oficial** e do acervo de 516 exportações locais. Nenhuma ficha foi apresentada como arquivo original. O [manifesto de originais](manifesto.json) registra byte a byte a origem e o SHA-256.

## Word históricos originais

| Motor | Documento Word original | Emissão UTC | SHA-256 |
| --- | --- | --- | --- |
| ECO 0.1.0 | [eco-0.1.0.docx](originais/eco-0.1.0.docx) | 2026-12-21T23:51:25Z | `c39e50af542f5d1526c1d451bd96fa11701b54ca06fd4decd5e53904a73aa68f` |
| LIMIAR 0.1.1 | [limiar-0.1.1.docx](originais/limiar-0.1.1.docx) | 2026-12-21T23:51:26Z | `17829b2a5f61fc57d90f71f66d492327f3f4362ee602037c0f235e7a56b338e6` |
| PRISMA 0.1.0 | [prisma-0.1.0.docx](originais/prisma-0.1.0.docx) | 2026-12-21T23:51:29Z | `fb25d9e0b7973ab222304e3586b3ba507330e190c1926fc1071b6c2806444093` |
| PULSO 0.1.0 | [pulso-0.1.0.docx](originais/pulso-0.1.0.docx) | 2026-12-21T23:51:30Z | `6ca58f152bd6d52950e0b684a200b37f67e736a4c035f8929eee4daa584eb90d` |

O lote histórico estava em `dados/exportados/documentos` da cópia de desenvolvimento da fábrica. A consulta somente leitura ao backup do catálogo de 516 registros classificou 4 como automáticos, 492 como extraídos, 19 registrados e 1 importado por código. **Não são 516 motores criados pelo MOTRIZ.** Nesta entrega só entram os quatro DOCX canônicos dos motores automáticos: os arquivos de teste e documentos de fontes extraídas/registradas não foram duplicados. O LIMIAR 0.1.0 está arquivado no catálogo; o DOCX canônico localizado é 0.1.1.

Os arquivos preservam as provas, o código e os exemplos sintéticos que o gerador registrou na época. Para a publicação, foram revisados texto e metadados XML, relações externas e ausência de macros/anexos. Nenhum motor foi reexecutado nesta primeira etapa. O nome do autor é o crédito original do projeto, não há caminho pessoal ou credencial nos quatro arquivos publicados. O número de prova no documento não é certificação nova nem mede generalização.

Não confundir DOCX com contrato `motor.json`, recibo `prova_de_fabrica.json` ou ficha compilada. Há uma versão posterior com 20 motores próprios/fundidos de fábrica, que não tinha DOCX nesse lote histórico. As novas emissões e a cobertura do restante do acervo estão abaixo.

## Reemissões técnicas v0.4 — 20 documentos novos

[Baixar ZIP com os 20 Word](regenerados-2026-12-22.zip) · [manifesto por arquivo e versão](manifesto-regenerados.json)

ZIP: **141.042 bytes** · SHA-256 `6dff87fb377af97f54539d31d53adc31d4e666be77fd130fe686ebbbc16b72b8`. O manifesto também está dentro do ZIP, e os 20 hashes foram conferidos dentro do pacote. Estes Word foram **emitidos em 22/12/2026**, não recuperados de um lote anterior.

| Motor | Versão | Origem do contrato | Arquivo dentro do ZIP |
| --- | --- | --- | --- |
| APRENDIZ | 0.1.0 | fundido | `aprendiz-0.1.0.docx` |
| ARIADNE | 0.1.0 | fundido | `ariadne-0.1.0.docx` |
| CADÊNCIA | 0.1.0 | proprio | `cadencia-0.1.0.docx` |
| CHARNEIRA | 0.1.0 | proprio | `charneira-0.1.0.docx` |
| DOBRAS | 0.1.0 | proprio | `dobras-0.1.0.docx` |
| ESFINGE | 0.1.0 | fundido | `esfinge-0.1.0.docx` |
| FISCAL | 0.1.0 | proprio | `fiscal-0.1.0.docx` |
| FLUIDO | 0.1.0 | proprio | `fluido-0.1.0.docx` |
| FOLHA | 0.1.0 | proprio | `folha-0.1.0.docx` |
| GARIMPO | 0.1.0 | fundido | `garimpo-0.1.0.docx` |
| JANUS | 0.1.0 | fundido | `janus-0.1.0.docx` |
| KAIRÓS | 0.1.0 | fundido | `kairos-0.1.0.docx` |
| LOGOS | 0.1.0 | fundido | `logos-0.1.0.docx` |
| MÉTIS | 0.1.0 | fundido | `metis-0.1.0.docx` |
| MÉTRON | 0.1.0 | fundido | `metron-0.1.0.docx` |
| PROTEU | 0.1.0 | fundido | `proteu-0.1.0.docx` |
| QUIMERA | 0.1.0 | fundido | `quimera-0.1.0.docx` |
| RASTRO | 0.1.0 | proprio | `rastro-0.1.0.docx` |
| VEREDITO | 0.1.0 | fundido | `veredito-0.1.0.docx` |
| VINCO | 0.1.0 | proprio | `vinco-0.1.0.docx` |

Os contratos e recibos históricos são do commit **local** `6bedb655953dff0ed6cc65723ad9a417d47f34df` (20 motores: 8 próprios e 12 fundidos). Usamos o gerador nativo `motriz/documento.py` da revisão local `b7d5206a0f1d61c960220101b72b2efe4ba90fc2`, em bancada descartável, com *executar_exemplo=false* e trava adicional contra execução. O manifesto distingue SHA-256 de contrato/arquivo de entrada/recibo dos bytes novos. As referências locais identificam a proveniência, não um commit público desses motores. A emissão pública preserva descrição, capacidades, interfaces, parâmetros, limites e resumo técnico dos recibos; não inclui a implementação, exemplos colhidos, caminhos pessoais, ligações privadas do grafo ou dados de treino. O exemplo é ilustrativo. Os 20 recibos marcavam aprovação de fábrica histórica; **zero motores reexecutados ou promovidos** na reemissão.

## Cobertura do acervo histórico de 516 Word

| Classificação cruzada com catálogo e versões arquivadas | Word no acervo local | Publicados nesta pasta |
| --- | ---: | ---: |
| Criação automática do MOTRIZ | 4 | 4 originais |
| Extraído de outro código/programa | 492 | 0 |
| Registrado no catálogo | 19 | 0 |
| Código importado | 1 | 0 |
| **Total histórico** | **516** | **4** |

O cruzamento recuperou 60 vínculos que só batiam com versões arquivadas. Há um inventário **local** por arquivo com nome, versão, origem, SHA-256 e estado. A varredura estrutural indicou **81 arquivos** para revisão adicional (61 marcadores de caminho, 19 de mídia e 1 de contato; indícios, não diagnóstico de segredo). O corpus extraído/registrado/IP de terceiros não foi publicado: mesmo documentos sem marcadores exigem confirmação da origem, do direito de redistribuir e revisão de texto, mídia e propriedades. Nenhum nome de registro alheio foi exposto neste índice. Arquivos originais, base de produção e os Word do DOCUMENTA anteriores permanecem intactos.

**Verificação:** Word renderizou os 24 documentos publicados (4 históricos + 20 reemissões, 99 páginas ao todo). Não houve página vazia ou texto detectado fora da folha; as folhas de contato foram inspecionadas. Os 24 DOCX foram conferidos como pacotes XML sem macros ou referências externas. Os PDFs e capturas do controle visual permaneceram locais.
