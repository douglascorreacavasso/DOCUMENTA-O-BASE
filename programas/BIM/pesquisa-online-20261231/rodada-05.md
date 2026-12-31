# BIM — Rodada 05 — Aprendizagem contínua, replay e avaliação neural

Pesquisa primária consultiva de 31/12/2026. 2 referências vinculadas neste programa, compartilhadas entre programas sem duplicar contagem. Nenhum teste físico, modelo alterado, treino ou pré-processamento final executado.

## Benchmark reprodutível
- Referência: [Carta et al. (2023), Avalanche: A PyTorch Library for Deep Continual Learning](https://jmlr.org/papers/v24/23-0130.html) — `fonte:21532feccb0eb31207c2eb47`.
- Evidência (infraestrutura_metodologica): A biblioteca separa fluxo de experiências, treinamento, modelos e avaliação, promovendo comparação repetível.
- Direitos: Paper primário; projeto Avalanche identifica código como MIT, dataset/licenças independentes. Somente referência e paráfrase autoral.
- Limite: Não instalar nem usar treinamento agora; versões, datasets e splits devem ser fixados explicitamente.
- Aplicação proposta: MNEMOS: contrato de experiência e checkpoint; MOTRIZ: esquema de teste reproduzível com versão e seed; BIM acompanha recibos, não treina por proxy.
- Hipótese não comprovada: Separar benchmark do treinamento impede confundir teste de pipeline com aprendizagem real.

## Mudança de distribuição
- Referência: [Ovadia et al. (2019), Can you trust your model's uncertainty?](https://proceedings.neurips.cc/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html) — `fonte:75f292d1f62d77d35c4c4a24`.
- Evidência (experimento_algoritmico): Benchmark empírico avalia calibração e acerto sob alterações de distribuição, registrando limites de métodos anteriores e variação por tarefa.
- Direitos: Artigo primário de conferência, licença de código não reconfirmada. Somente referência e paráfrase autoral.
- Limite: Calibração no domínio inicial não garante confiabilidade fora dele; sem inferências sobre pessoas.
- Aplicação proposta: MÉTRON e auditoria MNEMOS: conjunto reservado OOD sintético, medir erro/abstenção; BIM registra hold se condição não coberta.
- Hipótese não comprovada: Detecção de mudança e abstenção podem reduzir conclusões sem evidência.

## Controle
A relação conceito→motor é uma indicação de revisão, não integração, implementação ou prova de operação. Conjunto de evidências e critérios gerais: [rodada 05](../../../projetos-em-planejamento/pesquisa-online-20261231/rodada-05.md). Não replicar geometria/receita ou arquivo, não usar atuadores reais, e não tratar evidência de laboratório como segurança doméstica.
