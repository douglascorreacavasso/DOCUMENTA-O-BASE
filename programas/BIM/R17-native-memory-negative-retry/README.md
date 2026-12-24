# BIM R17 — Memory/ManagerHub nativos e retentativas autorizadas

24/12/2026. Adendo da documentação específica de BIM R16.3.1; não substitui o documento histórico, programa instalado ou bancos do proprietário.

[Candidato R17, teste e prova](https://github.com/douglascorreacavasso/BIM---o-Jarvis/tree/59aaf9f97e8173dc439eec6ea7217b11044e900b/experiencias/r17-native-memory-negative-retry). Alteração funcional de uma condição: recibo negativo não caracteriza objetivo já concluído com sucesso. A R16.3.1 já bloqueia dependência negativa, porém suprimia a retentativa válida com novo ID e nova autorização explícita do operador. R17 não reabre a tarefa terminal, não gera retentativa automaticamente nem despacha ações.

## Prova verificável

- Cópia candidata R16.2 autorizada (ZIP SHA-256 7218de4479917d013638779eb29a4a07e3b50c2dbb9b745cfdc9089c04642d44): Memory, ManagerHub, LiveQueue e Discussion reais, somente código extraído, sem dados privados. New API pública pinada por SHA 01396197… recuperada. Servidor R16.3.1 intacto; perfil SQLite novo e loopback no servidor.
- 34/34 verificações reais; seis grupos sintéticos inéditos, 19 jobs nativos read-only após start explícito, 18 recibos concluídos: 12 verificados e 6 negativos; 1 bloqueado. Memory real reteve 19 registros por hook, sem SQL manual, regra derivada de negativos e deduplicação sem nova contagem.
- 43 tarefas registradas via HTTP com provas. Baseline bloqueou retentativa válida em 6/6 grupos; R17 admite as seis e propõe 3 sob orçamento explícito versus 0 do controle. Dependências negativas, duplicatas concluídas com sucesso e retentativa negada preservam bloqueio; diagnóstico negativo explícito preservado.
- Reinício com os mesmos recibos e decisão, sem novo job; isolamento de cliente e cadeia nativa íntegra. 4/4 arquivos conferidos integralmente no GitHub, 1017 blobs ancestrais preservados.

Ganho procedural específico, não melhora neural ou inteligência geral. Nenhuma proposta executada, nenhum modelo, pesos, operação externa, dados históricos privados, PC ou main alterados. Pendências: navegador real e homologação visual, fila real supervisionada, eventual revisão do proprietário. Sem promoção automática.
