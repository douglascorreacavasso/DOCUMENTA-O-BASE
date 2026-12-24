# 29 — BIM---o-Jarvis | atualização 15/12/2026

[Índice e documento anterior](../../../INDICE-ATUALIZADO.md) · [Repositório](https://github.com/douglascorreacavasso/BIM---o-Jarvis)

**Estado:** HEAD público observado.

[HEAD fixado](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/564febfbd150435f8b9abd7eac29039ddd9c9e1d) · 2026-12-15T05:36:35Z.

## Mudanças registradas na branch padrão
Janela: desde 14/12/2026, 00h de Brasília; até 25 commits recentes. Os itens abaixo reproduzem registros de desenvolvimento, não homologação independente.

- 2026-12-15T05:36:35Z — [564febfbd1](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/564febfbd150435f8b9abd7eac29039ddd9c9e1d): Adotar auditor estático PTSA v1.0 e protocolo universal de organização
- 2026-12-15T04:18:54Z — [96ea219389](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/96ea21938916bce8b72e186f1e27f0312ab0a8f0): fix(modos): interpreta comandos explícitos e preserva pedidos curtos associados
- 2026-12-15T04:13:11Z — [4d7c238f01](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/4d7c238f0116450e1cec3cb4d4448ae04f279f76): feat(diagnostico): exporta métricas locais do último pedido sem conteúdo da conversa
- 2026-12-15T04:12:42Z — [7e2377d3b3](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/7e2377d3b3d759e84a3bc293fc11e88c977b8d56): fix(tour): reposiciona sem repetir voz e aguarda narração ao retomar
- 2026-12-15T02:18:52Z — [b11600898e](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/b11600898ef8dfb8c9229b9cb2e1d9e3aadba690): fix(gep): confirma episódio e gravação antes de registrar resposta
- 2026-12-15T02:17:53Z — [d386bf443c](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/d386bf443ca0f9776f2f867d050edc286ec43d5c): fix(fluxo): confirma resultado somente após validação do bloco final
- 2026-12-15T02:05:20Z — [06dfd079c6](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/06dfd079c66e2bd29cfdb183fb5c534b70069877): fix(tour): reserva turno de voz atomicamente e libera passo obsoleto
- 2026-12-15T02:04:42Z — [07d95e17d5](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/07d95e17d5d663dfd834bd4db5e5d84b228a62b9): fix(maestro): preserva contexto na recuperação e mostra diagnóstico integral
- 2026-12-15T00:50:09Z — [2b0b56cf5a](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/2b0b56cf5a2453786a0b68711a01c75ab7155d4d): Documenta escopo e limitações da recuperação e trava compartilhada
- 2026-12-15T00:49:43Z — [9be590c0e0](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/9be590c0e06541a8e5f265ce4d2ebd951eb71fbe): Estabilidade local e documentação: PROGRAMA/conversa\_orbital/index.html
- 2026-12-15T00:49:40Z — [e69d8defd3](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/e69d8defd335327bef9ef5097636e4dcf85edb35): Estabilidade local e documentação: PROGRAMA/conversa\_orbital/orbital.js
- 2026-12-15T00:49:36Z — [1d5a255c07](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/1d5a255c070de0c5d1f5f448d9b34466ebd5db0e): Estabilidade local e documentação: .github/workflows/testes.yml
- 2026-12-15T00:49:05Z — [6ea98c1cbf](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/6ea98c1cbf20865ab2e407952abbcf91dc7e15e1): Testa recuperação local, falha ambígua, limite de modelos e resposta truncada
- 2026-12-15T00:48:43Z — [f0ea9262a6](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/f0ea9262a643d8bd5f0a39f1b678302cbf13951f): Testes de exclusão entre processos, liberação e prazo da trava Ollama
- 2026-12-15T00:48:26Z — [a9be79a5e4](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/a9be79a5e4098f3089d6cdb9d7bb4f117dfe16d1): Integra trava e auditoria de recuperação: PROGRAMA/bat/bim\_conversa.py
- 2026-12-15T00:48:24Z — [92d786b5ea](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/92d786b5ea994227e87114dd1a4334b2cdb4d9a5): Integra trava e auditoria de recuperação: PROGRAMA/bat/bim\_provedores.py
- 2026-12-15T00:48:16Z — [eb1c95b6a0](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/eb1c95b6a0add4ab2a5694f24cecdfb2812c30c8): Maestro: fallback local limitado, rejeita truncamento e coordena geração com Infinity
- 2026-12-15T00:47:27Z — [326f8650d1](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/326f8650d186a2a8f4166e3d50b7020ecf841b3e): Adiciona trava cooperativa local de geração Ollama entre BIM e Infinity
- 2026-12-14T19:28:33Z — [346b495e2c](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/346b495e2c8e81ce56a80e7adaa30f0a6d6ec136): feat(conversas): pagina relatórios indexados e preserva sessão ao fechar prévia
- 2026-12-14T19:27:21Z — [d734051aa6](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/d734051aa68b70d318fdad84fa6c75a1b884a719): fix(orbital): valida resposta apresentável antes de confirmar conclusão
- 2026-12-14T19:10:37Z — [6dc31d25a3](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/6dc31d25a3aaef685a1dfe4756559d47be2fc903): fix(avisos): marca apenas lote entregue e apresenta texto antes da voz
- 2026-12-14T19:01:37Z — [2cca6d286d](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/2cca6d286d21069f15803cd7db9fdc06f308cfd3): fix(provedores): limita espera do painel sem repetir alterações
- 2026-12-14T18:55:18Z — [7c43b6d1d9](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/7c43b6d1d98b315a5bcc8045ba51df47085445c4): fix(conversa): isola consulta da fila e reconhecimento na troca de contexto
- 2026-12-14T16:55:46Z — [c3b3f776bc](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/c3b3f776bcc84cfa4d54cc4e3d11f7068408131f): fix(voz): interrompe reinícios repetidos quando microfone está indisponível
- 2026-12-14T16:55:19Z — [d12c90adca](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/d12c90adca8676eaeed5d03acddb0cf68b1fda7a): feat(conversas): abre prévia limitada dos relatórios indexados na árvore

**Limite da coleta inicial:** 25 registros; ver complemento paginado abaixo.

## Próxima revisão técnica
Conferir diffs, versão, manual, resultados de testes e capturas reais dos itens acima. A coleta não executa programas, não homologa instalação e não abrange outras branches ou releases. Preservar Word anterior.

## Complemento paginado — mesmo HEAD
Janela completa para este HEAD fixado, conforme paginação retornada. Total observado: 59. Registros adicionais: 34. Não equivale a revisar todos os diffs ou executar testes.

- 2026-12-14T16:53:19Z — [9cd35f40c9](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/9cd35f40c91949321405e6506aafa31819be74dc): fix(maestro): distingue modo profundo solicitado de modelo efetivamente disponível
- 2026-12-14T16:49:47Z — [4f62a0bc4d](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/4f62a0bc4da8337362e4d674727c142cfcbd1ac9): fix(conversa): reserva turno atomicamente antes de retomar espera
- 2026-12-14T16:43:49Z — [9cbeaeae32](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/9cbeaeae3285e28122e1a06f81a760467086fc22): fix(conversa): impede envio de pedido em espera para outra conversa
- 2026-12-14T16:43:27Z — [57c212f6b7](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/57c212f6b77b17ff87e8ae93abd909e7eb47b53c): fix(modelos): preserva edição e bloqueia operações sem configuração confirmada
- 2026-12-14T16:38:29Z — [d020c63176](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/d020c6317629c45d086e9964ca2b50dfd2cbe980): fix(anexos): usa limite integral correto e evita envio após troca de conversa
- 2026-12-14T16:33:04Z — [9a17e968d8](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/9a17e968d868b0e1ffd2585480b81fdf3713c126): fix(ponte): normaliza pedidos antes de encaminhar e alinha limite da fila
- 2026-12-14T16:26:49Z — [1d6f3d854f](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/1d6f3d854f37f6d96101f6efcb2c9dba603edd32): fix(conversa): preserva pedidos não enviados e rascunhos do usuário
- 2026-12-14T16:10:20Z — [7d20e9b749](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/7d20e9b749f71ded061fceb71f502428b95aa204): fix(orbital): integra encerramento no resultado final à resposta textual
- 2026-12-14T16:09:50Z — [8cd8195c65](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/8cd8195c659dcded7603c0df7d1e1027626d1f41): fix(orbital): mostra resposta completa antes da voz e informa tentativas do modelo
- 2026-12-14T15:58:14Z — [2a8de9be36](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/2a8de9be36b6bc1ad137c474cffd9324509ee00b): fix(orbital): monitora inatividade da ponte sem reexecutar pedidos
- 2026-12-14T15:57:44Z — [7a719923a6](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/7a719923a6d84f1ea65ec16c94cc5889634f9f43): fix(maestro): compartilha prazo entre tentativas de geração e recuperação
- 2026-12-14T15:55:02Z — [2e01cc623c](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/2e01cc623c8ad66cc131596ab275fee33c693b01): fix(voz): integra suspensão de escuta ao início do pedido e restaura após avisos
- 2026-12-14T15:54:18Z — [5e1a308acf](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/5e1a308acf69d85a043aa11f524e961de18fda60): fix(voz): interrompe narração obsoleta do tour e suspende escuta durante fala
- 2026-12-14T15:50:50Z — [527655c032](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/527655c03219c450e3504f08512a800a5c81f764): fix(voz): limita espera de síntese e preserva resposta textual
- 2026-12-14T14:05:59Z — [dd69d6512c](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/dd69d6512c3694a4ea52c7efb302064c71221904): fix(ponte): garante resultado final JSON válido sem repetir execução
- 2026-12-14T14:05:25Z — [13330cd702](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/13330cd70228a1391b89f35e03b91b49d6a43788): fix(tour): aguarda voz livre e descarta narrações obsoletas
- 2026-12-14T12:47:44Z — [845fdc580b](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/845fdc580b6df0a19f46e1bf499047d9968acd43): fix(maestro): fixa rota do modelo por turno e alinha registro ao núcleo
- 2026-12-14T12:47:09Z — [c1b50fbebe](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/c1b50fbebe884ca7a6fd109b6991496ac08031c2): fix(orbital): evita ditado duplicado e consultas sobrepostas à fila
- 2026-12-14T12:01:50Z — [ad99f057b8](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/ad99f057b85f0326779a86b90c6594b59973ced3): fix(modelos): confirma modelo testado e rejeita conteúdo local inválido
- 2026-12-14T12:01:01Z — [432c6281f2](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/432c6281f227527b14911770ae88843a23717342): fix(contexto): substitui estimativa fictícia por métricas reais da última geração
- 2026-12-14T11:17:04Z — [3173ab6aef](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/3173ab6aef037f8576ff00b38e31932427f1dcd0): fix(modelos): alinha endereço Ollama e valida configuração antes de alterar chaves
- 2026-12-14T11:16:26Z — [5664a2b993](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/5664a2b993da632d6e32593ead76ec07129e78ea): fix(modelos): protege configuração concorrente e gravação atômica
- 2026-12-14T06:45:13Z — [309e0044fb](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/309e0044fb4ccd2e2818168f8b95b1774347bb41): fix(maestro): tolera respostas malformadas e preserva fala após falhas de registro
- 2026-12-14T06:44:38Z — [a01cebd37a](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/a01cebd37a336c1bd3c622c819ddf8b624439c59): fix(conversa): elimina truncamento silencioso de pedidos e anexos na interface
- 2026-12-14T04:45:52Z — [2cbd9d909b](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/2cbd9d909bb3d9e44638ece63c4db4c512d9c8b4): fix(orbital): valida e limita leitura incremental dos eventos da ponte
- 2026-12-14T04:45:18Z — [f41259a8b7](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/f41259a8b75c0c960daef935ce7af1843ca476ce): fix(modelos): unifica seleção local e separa configuração de resposta real
- 2026-12-14T04:11:12Z — [13a502a85f](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/13a502a85f8c707dc5db90eb853e0aa7ce273c3d): fix(orbital): preserva etapas confirmadas e valida conclusão do núcleo
- 2026-12-14T04:10:28Z — [9af43fbdc1](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/9af43fbdc18c4fbc3f95ab806815d4af78bfa03b): fix(ponte): exclusão de consultas concorrentes nas três rotas de conversa
- 2026-12-14T03:52:28Z — [6c29239209](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/6c29239209fe62045bee516f346b849be317aa55): Adiciona manuais reais do BIM
- 2026-12-14T03:52:21Z — [7b686be242](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/7b686be242d89b50f311b5b703c4a6e2d96c1dd7): Completa recursos funcionais do BIM
- 2026-12-14T03:09:16Z — [ae138f492f](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/ae138f492ff5b9dcc4b89acef10fc2c25e318a91): fix(orbital): libera conversa quando reprodução de voz trava
- 2026-12-14T03:08:51Z — [22d6b8bec9](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/22d6b8bec9ec10d760dca25df44629e4db716e64): feat(orbital): transmite etapas reais do núcleo durante a conversa
- 2026-12-14T03:05:27Z — [defaf3fbb3](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/defaf3fbb3c7ce820ef09f8a6acc942f09cab22a): fix(orbital): sincroniza áudio real, contexto e fluxo observável
- 2026-12-14T03:04:10Z — [4798e4e184](https://github.com/douglascorreacavasso/BIM---o-Jarvis/commit/4798e4e184961b61d6bfc36e4368ef80f2ac6879): feat(desktop): mostra fluxo observável da ponte e evita duplicar pedido


## Continuidade — 24/12/2026 (candidata)

[Revisão individual / índice desta rodada](../../2026-12-24/rodada-candidatos/29-BIM.md) — **R16.2 candidato proposta; não despacho autônomo**. Nesta branch candidata a documentação anterior permanece integral; evidências negativas, versões, pendências, origem e promoção estão explicitadas na revisão vinculada. Não substituir o histórico ou o documento Word original.

### Complemento de publicação — 24/12/2026
BIM R16.2 fonte 0002e874..., 6/6 readback; confira a revisão individual.


## Continuação técnica R16.3 — 24/12/2026, candidato

[Repositório e testes exatos](https://github.com/douglascorreacavasso/BIM---o-Jarvis/tree/9b4ec933c0520184c5c23fe5b1442adf76225ad5/experiencias/r16-3-batch-planning). O planejador nativo de propostas agora possui candidato de empacotamento por prioridade explícita, com deduplicação e orçamento, sem inferir autorização. Em 160 cenários novos contra oráculo exaustivo, 160/160 decisões ótimas, 13 melhorias de perfil de prioridades, 147 empates e zero perdas vs R16.2; 251 propostas admissíveis versus 239. 26 empates reduziram tempo estimado. 17 testes dirigidos, 6 registros em SQLite em memória e stress de 200 tarefas (0,11324 s). Recibo _verified_failed_ preservado como evidência diagnóstica e terminal, sem liberar dependência que exige sucesso. Código puro e helpers nativos executados no servidor cloud, não o aplicativo integrado. Não há nova tarefa auto-inventada, despacho, treinamento ou inteligência geral demonstrada. Próxima etapa: API/UI, migração reversível e fila real supervisionada; nenhuma promoção da instalação. [Relatório dedicado](https://github.com/douglascorreacavasso/BIM---o-Jarvis/blob/9b4ec933c0520184c5c23fe5b1442adf76225ad5/experiencias/r16-3-batch-planning/README.md).
