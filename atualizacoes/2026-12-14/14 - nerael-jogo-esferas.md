# 14 - nerael-jogo-esferas — distinção de escopo

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao documento Word numerado existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/nerael-jogo-esferas) · [Commit observado](https://github.com/douglascorreacavasso/nerael-jogo-esferas/commit/27f97f3ddc50b5c8103f4f07e0aff84ff529e010).

Jogo independente de fusões de cores e evolução em 30 faixas, com tabuleiro de anéis, XP, descobertas canônicas ou inéditas, modo leve e orientação horizontal no celular. README a9c67daf2c78 documenta tutorial de três primárias, desbloqueio de branco/preto, fusão e evolução. Os commits de desempenho encontrados nesta rodada estão em Neurobica, não neste repositório; não atribuir a ele as correções sem integração demonstrada.

**Fluxo:** fila de cores → fundir/evoluir → validar faixa e receita → resultado e XP → inserir no tabuleiro → persistir progresso. Consultar [manual](https://github.com/douglascorreacavasso/nerael-jogo-esferas/blob/main/docs/MANUAL.md).

**Validação pendente:** carregamento, FPS, interação por toque e restauração offline em dispositivo físico. Prints atuais não verificados.

**Estado da evidência:** leitura de fontes e histórico do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
