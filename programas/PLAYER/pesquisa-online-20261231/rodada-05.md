# PLAYER — Rodada 05 — Aprendizagem contínua, replay e avaliação neural

Pesquisa primária consultiva de 31/12/2026. 1 referências vinculadas neste programa, compartilhadas entre programas sem duplicar contagem. Nenhum teste físico, modelo alterado, treino ou pré-processamento final executado.

## Replay em modelo de mundo
- Referência: [Kessler et al. (2023), The Effectiveness of World Models for Continual Reinforcement Learning](https://proceedings.mlr.press/v232/kessler23a.html) — `fonte:ab25c0664e9f9cdd359d903d`.
- Evidência (experimento_algoritmico): Os autores estudam estratégias de seleção de experiências e a interação entre retenção, transferência e exploração em modelos de mundo de cenários variáveis.
- Direitos: Artigo primário PMLR; licença de código/datasets não confirmada. Somente referência e paráfrase autoral.
- Limite: Resultados são de benchmarks simulados; não transportar para controle físico de robôs ou autonomia irrestrita.
- Aplicação proposta: PLAYER: cenários civis virtuais de exploração; MNEMOS: registro versão de ambiente e experiência; testar replay vs baseline com orçamento fixo.
- Hipótese não comprovada: Modelo de mundo pode organizar experiências, mas seu erro precisa ser avaliado em reserva independente.

## Controle
A relação conceito→motor é uma indicação de revisão, não integração, implementação ou prova de operação. Conjunto de evidências e critérios gerais: [rodada 05](../../../projetos-em-planejamento/pesquisa-online-20261231/rodada-05.md). Não replicar geometria/receita ou arquivo, não usar atuadores reais, e não tratar evidência de laboratório como segurança doméstica.
