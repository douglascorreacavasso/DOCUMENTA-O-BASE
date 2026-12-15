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

**Limite:** 25 registros dentro da janela; pode haver mais alterações anteriores.

## Próxima revisão técnica
Conferir diffs, versão, manual, resultados de testes e capturas reais dos itens acima. A coleta não executa programas, não homologa instalação e não abrange outras branches ou releases. Preservar Word anterior.
