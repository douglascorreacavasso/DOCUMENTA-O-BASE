# MOTRIZ — documentos originais dos motores

Complemento do [registro 61](../atualizacoes/2026-12-22/61-MOTRIZ-MOTORES-GERADOS.md) e da [consolidação](../atualizacoes/2026-12-22/PORTFOLIO-INTEGRACOES.md). Esta pasta contém **os arquivos Word realmente emitidos pelo MOTRIZ**, sem reescrita. O [manifesto](manifesto.json) registra byte a byte a origem e o SHA-256.

| Motor | Documento Word original | Emissão UTC | SHA-256 |
| --- | --- | --- | --- |
| ECO 0.1.0 | [eco-0.1.0.docx](originais/eco-0.1.0.docx) | 2026-12-21T23:51:25Z | `c39e50af542f5d1526c1d451bd96fa11701b54ca06fd4decd5e53904a73aa68f` |
| LIMIAR 0.1.1 | [limiar-0.1.1.docx](originais/limiar-0.1.1.docx) | 2026-12-21T23:51:26Z | `17829b2a5f61fc57d90f71f66d492327f3f4362ee602037c0f235e7a56b338e6` |
| PRISMA 0.1.0 | [prisma-0.1.0.docx](originais/prisma-0.1.0.docx) | 2026-12-21T23:51:29Z | `fb25d9e0b7973ab222304e3586b3ba507330e190c1926fc1071b6c2806444093` |
| PULSO 0.1.0 | [pulso-0.1.0.docx](originais/pulso-0.1.0.docx) | 2026-12-21T23:51:30Z | `6ca58f152bd6d52950e0b684a200b37f67e736a4c035f8929eee4daa584eb90d` |

O lote histórico estava em `dados/exportados/documentos` da cópia de desenvolvimento da fábrica. A consulta somente leitura ao backup do catálogo de 516 registros classificou 4 como automáticos, 492 como extraídos, 19 registrados e 1 importado por código. **Não são 516 motores criados pelo MOTRIZ.** Nesta entrega só entram os quatro DOCX canônicos dos motores automáticos: os arquivos de teste e documentos de fontes extraídas/registradas não foram duplicados. O LIMIAR 0.1.0 está arquivado no catálogo; o DOCX canônico localizado é 0.1.1.

Os arquivos preservam as provas, o código e os exemplos sintéticos que o gerador registrou na época. Para a publicação, foram revisados texto e metadados XML, relações externas e ausência de macros/anexos. Nenhum motor foi reexecutado nesta primeira etapa. O nome do autor é o crédito original do projeto, não há caminho pessoal ou credencial nos quatro arquivos publicados. O número de prova no documento não é certificação nova nem mede generalização.

Não confundir DOCX com contrato `motor.json`, recibo `prova_de_fabrica.json` ou ficha compilada. Há uma versão posterior com 20 motores próprios/fundidos de fábrica, que não tinha DOCX nesse lote histórico. A análise de novas emissões e do restante do acervo é separada.
