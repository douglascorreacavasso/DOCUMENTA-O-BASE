# Rodada 05 — Aprendizagem contínua, replay e avaliação neural

30/12–31/12/2026 — pesquisa online; 8 fontes primárias distintas; observações autorais, sem reprodução de artefatos.

## Síntese e limites
Descrever alternativas de replay e consolidação sem aplicar pesos. Planejar benchmark com grupos de fonte distintos, ordem temporal, reserva fixa, memória limitada, orçamento idêntico e baselines sem alteração neural. Medir retenção, transferência, erro por grupo, calibração e abstenção; comparar desempenho e custo. O pré-processamento final dependerá das 20 rodadas e autorização específica, não executar treino agora.

### 1. Transferência e esquecimento
- Fonte: [Lopez-Paz e Ranzato (2017), Gradient Episodic Memory for Continual Learning](https://proceedings.neurips.cc/paper/2017/hash/f87522788a2be2d171666752f97ddebb-Abstract.html)
- Evidência: experimento_algoritmico. O trabalho formaliza medidas de desempenho sobre tarefas em sequência e avalia restrições baseadas em experiências anteriores para reduzir perda.
- Direitos: Artigo de conferência primário; licença de código não confirmada. Somente link e resumo.
- Limite: Benchmark de classificação não prova aprendizagem geral, nem exige copiar algoritmo.
- Programas: MNEMOS, MOTRIZ.
- Teste proposto (não executado): Motor de avaliação proposto: matriz tarefa × checkpoint e transferência retroativa/prospectiva; teste com matriz sintética de esquecimento.
- Hipótese (não comprovada): Comparação de curvas por tarefa é mais informativa que acurácia final isolada.
- ID da fonte: `fonte:10682dadd3fed77e51d90123`

### 2. Consolidação seletiva
- Fonte: [Kirkpatrick et al. (2017), Overcoming catastrophic forgetting in neural networks](https://www.pnas.org/doi/10.1073/pnas.1611835114)
- Evidência: experimento_algoritmico. Os autores reduzem alterações nos parâmetros estimados importantes para tarefas antigas em experimento de classificação e jogos.
- Direitos: Artigo primário PNAS; acesso consultado PDF do editor, direitos específicos não reconfirmados. Somente link e resumo.
- Limite: A importância de parâmetros depende do modelo e distribuição; não é garantia de capacidade cognitiva ou estabilidade do grafo.
- Programas: MNEMOS, MOTRIZ.
- Teste proposto (não executado): MNEMOS: comparar modelo congelado e atualização experimental com conjunto reservado; motor de auditoria registra métricas antes/depois.
- Hipótese (não comprovada): Proteger competências prévias pode preservar desempenho sem bloquear todos os parâmetros.
- ID da fonte: `fonte:aaae84b1a2f0c779b8bf7894`

### 3. Replay com respostas anteriores
- Fonte: [Buzzega et al. (2020), Dark Experience for General Continual Learning](https://proceedings.neurips.cc/paper_files/paper/2020/hash/b704ea2c39778f07c617f6b7ce480e9e-Abstract.html)
- Evidência: experimento_algoritmico. O método combina recordações de exemplos e saídas anteriores do modelo, avaliando consistência sob fluxo contínuo e memória limitada.
- Direitos: Artigo primário de conferência; código/licença não confirmado. Somente link e resumo.
- Limite: Respostas antigas podem estar enviesadas; não tratar logits como verdade; usar validação separada.
- Programas: MNEMOS, MOTRIZ.
- Teste proposto (não executado): MNEMOS: comparar replay simples e registro de previsões com rótulos sintéticos; motor de avaliação reporta desempenho/consistência e memória.
- Hipótese (não comprovada): Guardar saídas antigas pode ajudar a detectar regressão além de acerto de rótulo.
- ID da fonte: `fonte:270011abc96361ced7461b10`

### 4. Seleção de recordações por interferência
- Fonte: [Aljundi et al. (2019), Online Continual Learning with Maximal Interfered Retrieval](https://proceedings.neurips.cc/paper/2019/hash/15825aee15eb335cc13f9b559f166ee8-Abstract.html)
- Evidência: experimento_algoritmico. Em vez de recuperar exemplos ao acaso, a pesquisa seleciona os candidatos cuja previsão pode piorar após nova atualização; houve ganhos nos benchmarks estudados.
- Direitos: Artigo de conferência primário; repositório citado, licença não conferida. Somente link e resumo.
- Limite: Critério não assegura representatividade, pode elevar custo de avaliação; não usar dados pessoais.
- Programas: MNEMOS, MOTRIZ.
- Teste proposto (não executado): Motor conceitual de curadoria: comparação de seleção aleatória, por classe e por perda prevista em dados sintéticos sob mesmo orçamento.
- Hipótese (não comprovada): Replay seletivo pode reduzir esquecimento em poucas classes mas precisa controle de cobertura.
- ID da fonte: `fonte:e17ea027c642dce7aeaa6db4`

### 5. Benchmark reprodutível
- Fonte: [Carta et al. (2023), Avalanche: A PyTorch Library for Deep Continual Learning](https://jmlr.org/papers/v24/23-0130.html)
- Evidência: infraestrutura_metodologica. A biblioteca separa fluxo de experiências, treinamento, modelos e avaliação, promovendo comparação repetível.
- Direitos: Paper primário; projeto Avalanche identifica código como MIT, dataset/licenças independentes. Somente link e resumo.
- Limite: Não instalar nem usar treinamento agora; versões, datasets e splits devem ser fixados explicitamente.
- Programas: MNEMOS, MOTRIZ, BIM.
- Teste proposto (não executado): MNEMOS: contrato de experiência e checkpoint; MOTRIZ: esquema de teste reproduzível com versão e seed; BIM acompanha recibos, não treina por proxy.
- Hipótese (não comprovada): Separar benchmark do treinamento impede confundir teste de pipeline com aprendizagem real.
- ID da fonte: `fonte:21532feccb0eb31207c2eb47`

### 6. Calibração
- Fonte: [Guo et al. (2017), On Calibration of Modern Neural Networks](https://proceedings.mlr.press/v70/guo17a.html)
- Evidência: experimento_algoritmico. Os autores comparam medidas de confiança e acerto e mostram que uma calibração posterior pode melhorar estimativas probabilísticas nos benchmarks estudados.
- Direitos: Artigo primário PMLR, licença de código não confirmada. Somente link e resumo.
- Limite: A calibração não transforma decisão incorreta em correta, nem pode usar o conjunto de teste para ajuste.
- Programas: MNEMOS, MOTRIZ.
- Teste proposto (não executado): MÉTRON: bins de confiança, erro de calibração e acurácia separados; teste sintético de modelo excessivamente confiante.
- Hipótese (não comprovada): A confiança de saída pode ser uma métrica separada do acerto real.
- ID da fonte: `fonte:3c51f14e61f1ca81dbc73d20`

### 7. Mudança de distribuição
- Fonte: [Ovadia et al. (2019), Can you trust your model's uncertainty?](https://proceedings.neurips.cc/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html)
- Evidência: experimento_algoritmico. Benchmark empírico avalia calibração e acerto sob alterações de distribuição, registrando limites de métodos anteriores e variação por tarefa.
- Direitos: Artigo primário de conferência, licença de código não reconfirmada. Somente link e resumo.
- Limite: Calibração no domínio inicial não garante confiabilidade fora dele; sem inferências sobre pessoas.
- Programas: MNEMOS, MOTRIZ, BIM.
- Teste proposto (não executado): MÉTRON e auditoria MNEMOS: conjunto reservado OOD sintético, medir erro/abstenção; BIM registra hold se condição não coberta.
- Hipótese (não comprovada): Detecção de mudança e abstenção podem reduzir conclusões sem evidência.
- ID da fonte: `fonte:75f292d1f62d77d35c4c4a24`

### 8. Replay em modelo de mundo
- Fonte: [Kessler et al. (2023), The Effectiveness of World Models for Continual Reinforcement Learning](https://proceedings.mlr.press/v232/kessler23a.html)
- Evidência: experimento_algoritmico. Os autores estudam estratégias de seleção de experiências e a interação entre retenção, transferência e exploração em modelos de mundo de cenários variáveis.
- Direitos: Artigo primário PMLR; licença de código/datasets não confirmada. Somente link e resumo.
- Limite: Resultados são de benchmarks simulados; não transportar para controle físico de robôs ou autonomia irrestrita.
- Programas: MNEMOS, PLAYER, MOTRIZ.
- Teste proposto (não executado): PLAYER: cenários civis virtuais de exploração; MNEMOS: registro versão de ambiente e experiência; testar replay vs baseline com orçamento fixo.
- Hipótese (não comprovada): Modelo de mundo pode organizar experiências, mas seu erro precisa ser avaliado em reserva independente.
- ID da fonte: `fonte:ab25c0664e9f9cdd359d903d`

