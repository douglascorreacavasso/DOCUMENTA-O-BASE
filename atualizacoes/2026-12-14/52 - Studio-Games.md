# 52 - Studio-Games — V0.4.0 — múltiplos níveis

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao acervo Word existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/Studio-Games).

README blob 5741f3d77a04: oficina única com projetos/cenas (até 64 níveis), mundos, biomas, itens, componentes, personagens, NPCs, regras, animação, gravidade AABB experimental, estilos, biblioteca de modelos e visualizador. Transições por tempo/portal, retorno ao editor sem persistir simulação, undo/redo até 40 operações, exportação workspace.studio-games.json e importação anterior/XODÓ. Biblioteca faz cópias independentes, não instâncias globais.

**Fluxo:** criar projeto/cenas → compor mundo → inserir personagens e NPCs → regras/animar → configurar transições → simular da cena ativa/inicial → parar/restaurar editor → exportar. Portal exige entrada na região; se jogador nasce nela, precisa sair e entrar. Não há persistência de inventário entre visitas, GLB ou exportação de jogo completo confirmada; rig avançado não confirmado neste repositório.

**Uso:** oficina.html, ABRIR_OFICINA.bat; npm test; build desktop/plugin candidato, não release homologada. [Arquitetura](https://github.com/douglascorreacavasso/Studio-Games/blob/main/docs/ARQUITETURA.md), [auditoria](https://github.com/douglascorreacavasso/Studio-Games/blob/main/docs/AUDITORIA_MULTIMOTOR.md). Capturas WebGL e homologação nativa pendentes.

**Estado da evidência:** leitura de fontes do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
