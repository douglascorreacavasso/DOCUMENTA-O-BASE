# BIM V3 — revisão 24/12/2026

**Estado técnico:** R16.2 candidato proposta; não despacho autônomo.

- Documento anterior: [29 - BIM---o-Jarvis.docx](../../../29%20-%20BIM---o-Jarvis.docx) (Word preservado integralmente)
- Companheiro Markdown existente: [29 - BIM---o-Jarvis.md](../../2026-12-15/revisao-integral/29%20-%20BIM---o-Jarvis.md) (referência de continuidade).

## Resultados e evidências
R16.2: triagem tipada default-off, backlog append-only por cliente com referências e prioridades explícitas, abstenção ou proposta, dedupe/dependências/idempotência. 96/96 portfolios holdout sintéticos (60 propostas,36 abstenções), 25 controles UI/HTTP, 8 reais pendentes, 4 default-off. 122 evidências/70 decisões após rodada real; 5 tarefas propostas e operador auditou manualmente; QA44/MRC 62/62. 6 tarefas bloqueadas preservadas sem fabricar autorização. Hash memória anterior/candidata (sem alteração) 22886782c790bc97ebe312fa8cc5cac7e77e64e462be2b0720e2c98d78f7b05d. Não executa comandos, rede, GPU, serviço, nem agenda automaticamente. Sem treino neural ou prova de evolução geral; recibos verificam operações, não aprovação humana, identidade ou aprendizado semântico. [Fonte candidata R16.2 publicada](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/0002e874fa164ad8458f8bc0726b8696b1b659db): três fontes e patch contra R16.1 local com pin exato (ancestral público 7319e390edffd18a744612181a2fca7001dbe8da), 6/6 readback exato, somente agregado, sem SQLite, grants, IDs, caminhos ou recibos privados. Não aplica diretamente ao R15 sem recuperar a base R16.1 compatível.

## Regra de promoção
Experimentos e candidatos não equivalem a versão estável, instalação, produto aprovado ou autorização externa. Preservar originais, grafo, aprendizado e negativos; avaliar com prova real e aval explícito antes de promoção. Códigos sem confirmação de commit específico nesta revisão permanecem pendentes de publicação verificada. Pacotes privados permanecem privados; não publicar mídias, chaves ou logs sensíveis.

[Índice da rodada](README.md) · [Princípio de exploração e governança](GOVERNANCA-APRENDIZADO.md).


## Continuação técnica R16.3 — 24/12/2026, candidato

[Repositório e testes exatos](https://github.com/douglascorreacavasso/BIM---o-Jarvis/tree/9b4ec933c0520184c5c23fe5b1442adf76225ad5/experiencias/r16-3-batch-planning). O planejador nativo de propostas agora possui candidato de empacotamento por prioridade explícita, com deduplicação e orçamento, sem inferir autorização. Em 160 cenários novos contra oráculo exaustivo, 160/160 decisões ótimas, 13 melhorias de perfil de prioridades, 147 empates e zero perdas vs R16.2; 251 propostas admissíveis versus 239. 26 empates reduziram tempo estimado. 17 testes dirigidos, 6 registros em SQLite em memória e stress de 200 tarefas (0,11324 s). Recibo _verified_failed_ preservado como evidência diagnóstica e terminal, sem liberar dependência que exige sucesso. Código puro e helpers nativos executados no servidor cloud, não o aplicativo integrado. Não há nova tarefa auto-inventada, despacho, treinamento ou inteligência geral demonstrada. Próxima etapa: API/UI, migração reversível e fila real supervisionada; nenhuma promoção da instalação. [Relatório dedicado](https://github.com/douglascorreacavasso/BIM---o-Jarvis/blob/9b4ec933c0520184c5c23fe5b1442adf76225ad5/experiencias/r16-3-batch-planning/README.md).
