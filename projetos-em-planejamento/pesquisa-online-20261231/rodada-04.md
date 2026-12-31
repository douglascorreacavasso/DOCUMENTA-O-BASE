# Rodada 04 — Músculos artificiais e caracterização de materiais

30/12–31/12/2026 — pesquisa online; 8 fontes primárias distintas; observações autorais, sem reprodução de artefatos.

## Síntese e limites
Organizar classes de transdução (térmica, fluídica, por estado de material) com separação de caracterização, observação e limite. O procedimento computacional é comparação de registros sintéticos e curvas fictícias com unidades, condições, drift e repetibilidade; nenhum experimento físico, composição química, pressão, fonte de energia ou aquecimento proposto. Toda capacidade física permanece não verificada.

### 1. Atuação térmica de fibras
- Fonte: [Haines et al. (2014), Artificial muscles from fishing line and sewing thread](https://pubmed.ncbi.nlm.nih.gov/24558156/)
- Evidência: experimento_relato_resumo. O artigo demonstra efeitos reversíveis de fibras poliméricas em aplicações têxteis e mudanças de forma induzidas por temperatura.
- Direitos: Resumo bibliográfico primário em PubMed; direitos de reprodução e material não confirmados. Somente link e resumo.
- Limite: Não repetir condições de aquecimento, montagem ou carga; risco térmico e falha de polímero, nenhuma instrução física.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): MOTRIZ: catálogo conceitual de mecanismo de transdução e variáveis de resposta; teste de classificação por fonte energética.
- Hipótese (não comprovada): A comparação de atuadores deve incluir tempos de ida/volta, não só deslocamento.
- ID da fonte: `fonte:1967f2658b8f8d96292eeb84`

### 2. Músculo fluídico sensorado
- Fonte: [Modeling and Analysis of a High-Displacement Pneumatic Artificial Muscle With Integrated Sensing (2018)](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00136/full)
- Evidência: experimento_modelagem. O estudo integra observação de deslocamento e pressão e compara o comportamento a modelos, discutindo atrito, fadiga e limitações de materiais.
- Direitos: Artigo primário aberto; licença específica não reconfirmada. Somente link e resumo.
- Limite: Não derivar dimensionamento, pressão de operação, ou potência segura de leitura bibliográfica.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): AFERIDOR: campos de desgaste, calibração e incerteza; dataset sintético com drift de sensor e resposta desconhecida.
- Hipótese (não comprovada): A estimativa da resposta precisa preservar a diferença entre observação e modelo.
- ID da fonte: `fonte:cd41cc800b34087b792f94c7`

### 3. Sinal próprio da deformação
- Fonte: [Self-Sensing Pneumatic Compressing Actuator (2020)](https://www.frontiersin.org/journals/neurorobotics/articles/10.3389/fnbot.2020.572856/full)
- Evidência: experimento. A pesquisa compara observação do próprio atuador à resposta mecânica, reconhecendo compromisso entre flexibilidade e capacidade de manter forma.
- Direitos: Artigo primário aberto; direitos específicos da implementação não reconfirmados. Somente link e resumo.
- Limite: Nenhum parâmetro pneumático ou construção; sinal indireto requer calibração e validação por padrão independente.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): AFERIDOR: controle sintético de sensor independente e estimativa indireta; marcar incerteza se referências divergem.
- Hipótese (não comprovada): Medição interna isolada não deve substituir evidência externa.
- ID da fonte: `fonte:ded3444f6426539d47650330`

### 4. Degradação por ciclos
- Fonte: [Tsai et al. (2025), High cycle performance of twisted and coiled polymer actuators](https://www.sciencedirect.com/science/article/pii/S0924424724010355)
- Evidência: experimento. O estudo acompanha mudanças de comprimento e desempenho após uso repetido, utilizando condições iniciais distintas para comparar durabilidade.
- Direitos: Artigo aberto com Creative Commons indicada; variante não confirmada. Somente link e resumo.
- Limite: Não usar contagem de ciclos do artigo como vida útil nominal de outro material; sem procedimento de fabrico.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): MÉTRON/AFERIDOR: análise offline de tendência, baseline inicial e intervalo de incerteza em séries sintéticas.
- Hipótese (não comprovada): O drift de uma característica de referência pode preceder falhas mesmo quando o mecanismo ainda funciona.
- ID da fonte: `fonte:b504c938135f90d81a25a645`

### 5. Anisotropia de material
- Fonte: [Covalent-supramolecular hybrid polymers as muscle-inspired anisotropic actuators (2018)](https://www.nature.com/articles/s41467-018-04800-w)
- Evidência: experimento_modelagem. Os pesquisadores examinam a relação entre orientação interna de um material macio e deformação direcional, com modelos e experimentos em meio aquoso.
- Direitos: Artigo de pesquisa Nature Communications, licença específica não reconfirmada. Somente link e resumo.
- Limite: Sem protocolo químico, síntese ou uso corporal; material de laboratório não é componente cotidiano substituível.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): PRANCHETA: anisotropia declarada, orientação, ambiente de ensaio; AFERIDOR rejeita ficha sem condição ambiental.
- Hipótese (não comprovada): A orientação deve fazer parte dos metadados mecânicos, não ser assumida isotrópica.
- ID da fonte: `fonte:373f56774df0e342cc23e4ed`

### 6. Mudança de forma em microestruturas
- Fonte: [Hydrogel muscles powering reconfigurable micro-metastructures with wide-spectrum programmability (2023)](https://www.nature.com/articles/s41563-023-01649-3)
- Evidência: experimento_relato_resumo. O artigo relata reconfiguração de estruturas microscópicas por deformação de hidrogel e por características do arranjo geométrico.
- Direitos: Resumo público do editor; direitos não confirmados. Somente link e resumo.
- Limite: Escala micro e comportamento em laboratório não provam viabilidade macroscópica, durabilidade ou desempenho para cozinha.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): PRANCHETA: taxonomia de interação geometria/material, rótulo escala; benchmark rejeita escalonamento sem evidência.
- Hipótese (não comprovada): Separar efeito de material da estrutura torna hipóteses de escalonamento auditáveis.
- ID da fonte: `fonte:1c5552cb19167d5d6a54e3ac`

### 7. Integração de compósito deformável
- Fonte: [Soft material for soft actuators (2017)](https://www.nature.com/articles/s41467-017-00685-3)
- Evidência: experimento. Demonstrações experimentais associam um material deformável a diferentes formas de atuadores e a tarefas de manipulação delicada.
- Direitos: Artigo primário Nature Communications; licença específica não reconfirmada. Somente link e resumo.
- Limite: O artigo contempla aquecimento; não copiar circuito, composição ou condições de operação, nem assumir seguro em contato humano.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): AFERIDOR: ficha de condições de ensaio e alertas térmicos; motor de triagem documental mantém hold sem parâmetros certificados.
- Hipótese (não comprovada): O mesmo material em formatos distintos pode exigir provas de segurança distintas.
- ID da fonte: `fonte:5eb2223d2ce9d6b7e1e3ad52`

### 8. Recuperação térmica
- Fonte: [Fabric muscle with a cooling acceleration structure for upper limb assistance soft exosuits (2022)](https://www.nature.com/articles/s41598-022-15682-w)
- Evidência: experimento. O trabalho investiga tempo de relaxamento de atuadores de memória de forma incorporados a tecido e demonstra que recuperação pode limitar frequência.
- Direitos: Artigo primário Scientific Reports; licença/artefatos não reconfirmados. Somente link e resumo.
- Limite: Estudo de assistência corporal não equivale a suporte clínico ou uso doméstico; sem circuito, temperatura ou construção.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): MÉTRON: avaliar tempos de relaxamento em logs sintéticos; AFERIDOR: rótulo recuperação incompleta antes de ciclo seguinte.
- Hipótese (não comprovada): Critério de retorno a referência pode prevenir acumulação de erro em modelos conceituais.
- ID da fonte: `fonte:95b6bac6c8c5f80fa5da6e27`

