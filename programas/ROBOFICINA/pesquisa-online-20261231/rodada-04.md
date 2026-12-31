# ROBOFICINA — Rodada 04 — Músculos artificiais e caracterização de materiais

Pesquisa primária consultiva de 31/12/2026. 8 referências vinculadas neste programa, compartilhadas entre programas sem duplicar contagem. Nenhum teste físico, modelo alterado, treino ou pré-processamento final executado.

## Atuação térmica de fibras
- Referência: [Haines et al. (2014), Artificial muscles from fishing line and sewing thread](https://pubmed.ncbi.nlm.nih.gov/24558156/) — `fonte:1967f2658b8f8d96292eeb84`.
- Evidência (experimento_relato_resumo): O artigo demonstra efeitos reversíveis de fibras poliméricas em aplicações têxteis e mudanças de forma induzidas por temperatura.
- Direitos: Resumo bibliográfico primário em PubMed; direitos de reprodução e material não confirmados. Somente referência e paráfrase autoral.
- Limite: Não repetir condições de aquecimento, montagem ou carga; risco térmico e falha de polímero, nenhuma instrução física.
- Aplicação proposta: MOTRIZ: catálogo conceitual de mecanismo de transdução e variáveis de resposta; teste de classificação por fonte energética.
- Hipótese não comprovada: A comparação de atuadores deve incluir tempos de ida/volta, não só deslocamento.

## Músculo fluídico sensorado
- Referência: [Modeling and Analysis of a High-Displacement Pneumatic Artificial Muscle With Integrated Sensing (2018)](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00136/full) — `fonte:cd41cc800b34087b792f94c7`.
- Evidência (experimento_modelagem): O estudo integra observação de deslocamento e pressão e compara o comportamento a modelos, discutindo atrito, fadiga e limitações de materiais.
- Direitos: Artigo primário aberto; licença específica não reconfirmada. Somente referência e paráfrase autoral.
- Limite: Não derivar dimensionamento, pressão de operação, ou potência segura de leitura bibliográfica.
- Aplicação proposta: AFERIDOR: campos de desgaste, calibração e incerteza; dataset sintético com drift de sensor e resposta desconhecida.
- Hipótese não comprovada: A estimativa da resposta precisa preservar a diferença entre observação e modelo.

## Sinal próprio da deformação
- Referência: [Self-Sensing Pneumatic Compressing Actuator (2020)](https://www.frontiersin.org/journals/neurorobotics/articles/10.3389/fnbot.2020.572856/full) — `fonte:ded3444f6426539d47650330`.
- Evidência (experimento): A pesquisa compara observação do próprio atuador à resposta mecânica, reconhecendo compromisso entre flexibilidade e capacidade de manter forma.
- Direitos: Artigo primário aberto; direitos específicos da implementação não reconfirmados. Somente referência e paráfrase autoral.
- Limite: Nenhum parâmetro pneumático ou construção; sinal indireto requer calibração e validação por padrão independente.
- Aplicação proposta: AFERIDOR: controle sintético de sensor independente e estimativa indireta; marcar incerteza se referências divergem.
- Hipótese não comprovada: Medição interna isolada não deve substituir evidência externa.

## Degradação por ciclos
- Referência: [Tsai et al. (2025), High cycle performance of twisted and coiled polymer actuators](https://www.sciencedirect.com/science/article/pii/S0924424724010355) — `fonte:b504c938135f90d81a25a645`.
- Evidência (experimento): O estudo acompanha mudanças de comprimento e desempenho após uso repetido, utilizando condições iniciais distintas para comparar durabilidade.
- Direitos: Artigo aberto com Creative Commons indicada; variante não confirmada. Somente referência e paráfrase autoral.
- Limite: Não usar contagem de ciclos do artigo como vida útil nominal de outro material; sem procedimento de fabrico.
- Aplicação proposta: MÉTRON/AFERIDOR: análise offline de tendência, baseline inicial e intervalo de incerteza em séries sintéticas.
- Hipótese não comprovada: O drift de uma característica de referência pode preceder falhas mesmo quando o mecanismo ainda funciona.

## Anisotropia de material
- Referência: [Covalent-supramolecular hybrid polymers as muscle-inspired anisotropic actuators (2018)](https://www.nature.com/articles/s41467-018-04800-w) — `fonte:373f56774df0e342cc23e4ed`.
- Evidência (experimento_modelagem): Os pesquisadores examinam a relação entre orientação interna de um material macio e deformação direcional, com modelos e experimentos em meio aquoso.
- Direitos: Artigo de pesquisa Nature Communications, licença específica não reconfirmada. Somente referência e paráfrase autoral.
- Limite: Sem protocolo químico, síntese ou uso corporal; material de laboratório não é componente cotidiano substituível.
- Aplicação proposta: PRANCHETA: anisotropia declarada, orientação, ambiente de ensaio; AFERIDOR rejeita ficha sem condição ambiental.
- Hipótese não comprovada: A orientação deve fazer parte dos metadados mecânicos, não ser assumida isotrópica.

## Mudança de forma em microestruturas
- Referência: [Hydrogel muscles powering reconfigurable micro-metastructures with wide-spectrum programmability (2023)](https://www.nature.com/articles/s41563-023-01649-3) — `fonte:1c5552cb19167d5d6a54e3ac`.
- Evidência (experimento_relato_resumo): O artigo relata reconfiguração de estruturas microscópicas por deformação de hidrogel e por características do arranjo geométrico.
- Direitos: Resumo público do editor; direitos não confirmados. Somente referência e paráfrase autoral.
- Limite: Escala micro e comportamento em laboratório não provam viabilidade macroscópica, durabilidade ou desempenho para cozinha.
- Aplicação proposta: PRANCHETA: taxonomia de interação geometria/material, rótulo escala; benchmark rejeita escalonamento sem evidência.
- Hipótese não comprovada: Separar efeito de material da estrutura torna hipóteses de escalonamento auditáveis.

## Integração de compósito deformável
- Referência: [Soft material for soft actuators (2017)](https://www.nature.com/articles/s41467-017-00685-3) — `fonte:5eb2223d2ce9d6b7e1e3ad52`.
- Evidência (experimento): Demonstrações experimentais associam um material deformável a diferentes formas de atuadores e a tarefas de manipulação delicada.
- Direitos: Artigo primário Nature Communications; licença específica não reconfirmada. Somente referência e paráfrase autoral.
- Limite: O artigo contempla aquecimento; não copiar circuito, composição ou condições de operação, nem assumir seguro em contato humano.
- Aplicação proposta: AFERIDOR: ficha de condições de ensaio e alertas térmicos; motor de triagem documental mantém hold sem parâmetros certificados.
- Hipótese não comprovada: O mesmo material em formatos distintos pode exigir provas de segurança distintas.

## Recuperação térmica
- Referência: [Fabric muscle with a cooling acceleration structure for upper limb assistance soft exosuits (2022)](https://www.nature.com/articles/s41598-022-15682-w) — `fonte:95b6bac6c8c5f80fa5da6e27`.
- Evidência (experimento): O trabalho investiga tempo de relaxamento de atuadores de memória de forma incorporados a tecido e demonstra que recuperação pode limitar frequência.
- Direitos: Artigo primário Scientific Reports; licença/artefatos não reconfirmados. Somente referência e paráfrase autoral.
- Limite: Estudo de assistência corporal não equivale a suporte clínico ou uso doméstico; sem circuito, temperatura ou construção.
- Aplicação proposta: MÉTRON: avaliar tempos de relaxamento em logs sintéticos; AFERIDOR: rótulo recuperação incompleta antes de ciclo seguinte.
- Hipótese não comprovada: Critério de retorno a referência pode prevenir acumulação de erro em modelos conceituais.

## Controle
A relação conceito→motor é uma indicação de revisão, não integração, implementação ou prova de operação. Conjunto de evidências e critérios gerais: [rodada 04](../../../projetos-em-planejamento/pesquisa-online-20261231/rodada-04.md). Não replicar geometria/receita ou arquivo, não usar atuadores reais, e não tratar evidência de laboratório como segurança doméstica.
