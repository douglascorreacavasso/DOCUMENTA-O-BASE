# BIM R19 — interface nativa Edge/Windows, 25/12/2026

[Experiência candidata e provas permanentes](https://github.com/douglascorreacavasso/BIM---o-Jarvis/tree/dcd517f6730e30f61e174346d18885949f7abee1/experiencias/r19-native-edge) · [CI Windows aprovada](https://github.com/douglascorreacavasso/BIM---o-Jarvis/actions/runs/51774605535).

R19 verifica o painel R16.3.1 conectado à Memory e ManagerHub reais e seletor R17. Mantém runtime e regras intactos, R18 preservado, sem instalar no computador físico.

- 29/29 checks em Edge 159.0.4402.55, Windows Server 2022, Python 3.12.10. 19 pins de fontes + 3 ativos orbitais + 1 New API nativa.
- Três recibos sintéticos novos gerados explicitamente por bancada local somente leitura, memória com dois positivos e um negativo. Oito tarefas registradas pela UI, uma retentativa proposta após recibo negativo; dependência negativa, duplicata de sucesso e negativa de autorização bloqueadas. Diagnóstico negativo continua elegível.
- Confirmação, revogação, replay idempotente, conflito de orçamento e reabertura do App verificados na interface Ferramentas / Gerência. Zero jobs adicionais após proposta, zero no ManagerHub após reinício, zero modelo, peso alterado ou ação externa.
- 30 requisições locais / 30 respostas, seis POSTs de registro/triagem, uma única recusa 409 intencional, sem falha de request ou erro JS. Estilo original orbital HTTP 200, fundo escuro e grid computados, três PNG 1366×900. A primeira CI funcional 25/25 ficou sem CSS pela omissão do harness; recibo e captura preservados, correção de hidratação apenas, sem somar resultados.

[Recibo final](https://github.com/douglascorreacavasso/BIM---o-Jarvis/blob/dcd517f6730e30f61e174346d18885949f7abee1/experiencias/r19-native-edge/proof/proof-r19.json) · [Ferramentas](https://github.com/douglascorreacavasso/BIM---o-Jarvis/blob/dcd517f6730e30f61e174346d18885949f7abee1/experiencias/r19-native-edge/proof/01-tools-result.png) · [Gerência](https://github.com/douglascorreacavasso/BIM---o-Jarvis/blob/dcd517f6730e30f61e174346d18885949f7abee1/experiencias/r19-native-edge/proof/02-manager-result.png) · [Reinício](https://github.com/douglascorreacavasso/BIM---o-Jarvis/blob/dcd517f6730e30f61e174346d18885949f7abee1/experiencias/r19-native-edge/proof/03-restarted-result.png).

Não homologa inteligência geral, aprendizado neural, execução autônoma, instalação em Windows físico, fila e dados produtivos nem estética integral. Sem dados privados, segredos, main ou versão instalada alterados. Etapa restante: homologar cópia no ambiente físico quando disponível, sem promoção automática; não executar mesma bateria apenas para repetir números.
