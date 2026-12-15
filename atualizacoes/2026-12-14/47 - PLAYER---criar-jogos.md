# 47 - PLAYER---criar-jogos — rig, poses e NPCs

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao documento Word numerado existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/PLAYER---criar-jogos) · [Commit observado](https://github.com/douglascorreacavasso/PLAYER---criar-jogos/commit/7a331cab2c8bfb69b36b0be0f2bb05d89c92952c).

Commits recentes: memória de componentes e fusão 2D com prévia/desfazer; auditoria de fases, teste headless e validação de fusões; rig articulado, biblioteca de poses, navegação e objetivos de NPCs; timeline editável com eventos e arena fictícia. Arquivos do último commit: animation_timeline.js, npc_arena.js, rig_npc_mesa.js, npc_timeline.test.js e documentos/RIG_NPC.md.

**Fluxo:** importar/selecionar personagem → configurar rig e poses → criar timeline e eventos → definir objetivos NPC → calcular navegação → simular regras e movimento → auditar → salvar/exportar. O requisito de encaixar automaticamente malha sólida importada em rig e animar toda a massa exige prova de skinning/deformação; não está confirmado pelo título dos commits.

**Testes:** fonte do teste inclui inserção/substituição de keyframes, eventos sem repetição, limites de tempo e arena com/sem obstáculos, limites de HP e projéteis. Não repetidos nesta rodada. [Manual rig/NPC](https://github.com/douglascorreacavasso/PLAYER---criar-jogos/blob/main/documentos/RIG_NPC.md). Prints reais da timeline, rig e NPC em execução pendentes.

**Estado da evidência:** leitura de fontes e histórico do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
