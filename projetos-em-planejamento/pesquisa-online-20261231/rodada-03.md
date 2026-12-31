# Rodada 03 — Cabos, tendões e agarradores inspirados no polvo

30/12–31/12/2026 — pesquisa online; 7 fontes primárias distintas; observações autorais, sem reprodução de artefatos.

## Síntese e limites
Tratar atuador, caminho do tendão, contato e aderência como componentes distintos. Comparar cenários virtuais com sequência de retorno, vedação desconhecida, superfície deformável e detecção tátil discordante; medir proporção de decisões inconclusivas e falsos contatos, não desempenho físico. Mecanismos a consultar apenas pelo designer nativo ROBOFICINA.

### 1. Conformação e aderência independentes
- Fonte: [Octopus-Inspired Soft Arm with Suction Cups for Enhanced Grasping Tasks in Confined Environments (2019)](https://advanced.onlinelibrary.wiley.com/doi/10.1002/aisy.201900041)
- Evidência: experimento. A pesquisa combina conformação de um corpo flexível com pontos de adesão, identifica diferenças entre superfícies e meios e relata limitações de diferentes copos.
- Direitos: Artigo do editor; direitos específicos não confirmados, somente paráfrase. Somente link e resumo.
- Limite: Não transferir comportamento aquático ou superficial para alimentos e vidro em cozinha.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): AFERIDOR: modelo declarativo de tipos de contato e resultado desconhecido quando vedação não informada; simular comparação de superfícies.
- Hipótese (não comprovada): Aderência e forma do braço devem ser indicadores separados.
- ID da fonte: `fonte:e7352405a13e668b97fac1ee`

### 2. Separação de tarefas de aderência
- Fonte: [Design and Testing of a Single-Tentacle Soft Gripper with an Embedded Suction Cup (2024)](https://www.sciencedirect.com/science/article/pii/S2212827124004116)
- Evidência: experimento. O estudo caracteriza flexão, mudança de forma e comportamento de desprendimento como medições distintas em protótipo de uma única extensão flexível.
- Direitos: Texto aberto com licença Creative Commons indicada; variante não confirmada. Somente link e resumo.
- Limite: O resumo não justifica parâmetros de operação doméstica ou aplicação física sem avaliação.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): AFERIDOR: esquema com campos de flexão, contato e soltura; teste sintético de dados nulos e resultados contraditórios.
- Hipótese (não comprovada): Uma avaliação modular detecta falha de retenção mesmo com boa conformidade.
- ID da fonte: `fonte:dd37d82a4d83f2db8f14da66`

### 3. Sensoriamento integrado
- Fonte: [Glowing Sucker Octopus-Inspired Soft Robotic Gripper for Underwater Self-Adaptive Grasping and Sensing (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9189663/)
- Evidência: experimento. Os autores mostram modos de contato por envolvimento e adesão em vários objetos, com uma função sensorial, inclusive em contexto subaquático.
- Direitos: Texto público PMC, licença específica não reconfirmada. Somente link e resumo.
- Limite: Condições do artigo não equivalem ao uso doméstico e não provam segurança com pessoas.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): AFERIDOR + motor consultivo de observação: classificar confirmação de contato, incerteza, soltura; sem comando a hardware.
- Hipótese (não comprovada): Um classificador de contato pode distinguir confirmação sensorial de fechamento geométrico.
- ID da fonte: `fonte:16f4611e7ac7494a262a7253`

### 4. Adaptação de superfície
- Fonte: [Goshtasbi e Sadeghi (2023), A bioinspired stiffness tunable sucker](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2023.1080015/full)
- Evidência: experimento. Os autores investigam um contato que se adapta à inclinação da superfície antes da mudança de rigidez, envolvendo avaliação de fixação.
- Direitos: CC BY explicitamente confirmado; sem reprodução de hardware. Somente link e resumo.
- Limite: Não confundir aderência a uma superfície angular de bancada com capacidade universal; nenhuma instrução pneumática.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): PRANCHETA: estados declarativos adaptar/confirmar/liberar; AFERIDOR: verificar estados em simulação com falha de leitura.
- Hipótese (não comprovada): Uma sequência lógica de confirmação explícita elimina falsos positivos de contato.
- ID da fonte: `fonte:01ad00d7290048cc22efa371`

### 5. Coordenação palmar e digital
- Fonte: [Soft robotic hand with tactile palm-finger coordination (2025)](https://www.nature.com/articles/s41467-025-57741-6)
- Evidência: experimento_relato_resumo. Os ensaios com objetos de geometrias variadas indicam uma contribuição da informação tátil da palma para manipulação coordenada e retenção.
- Direitos: Resumo e trechos primários indexados; página integral indisponível neste acesso, licença não confirmada. Somente link e resumo.
- Limite: Não extrapolar velocidade, capacidade de carga ou desempenho fora do conjunto experimental.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): AFERIDOR: comparar dados sintéticos de palma, dedos e ambos, registrar falsos positivos; MNEMOS: evidências temporais de contato.
- Hipótese (não comprovada): Combinar observações de regiões diferentes pode melhorar estimativa de contato.
- ID da fonte: `fonte:77cf929acf02d7fe2e8d2df9`

### 6. Memória mecânica do tendão
- Fonte: [Do et al. (2014), An investigation of friction-based tendon sheath model appropriate for control purposes](https://www.sciencedirect.com/science/article/abs/pii/S0888327013003890)
- Evidência: experimento_modelagem_resumo. A pesquisa identifica histerese e atraso de força associados ao atrito da transmissão, validados em bancada; movimento de puxar e de liberar pode ter comportamento diferente.
- Direitos: Resumo público do editor, licença/reprodução de código não confirmadas. Somente link e resumo.
- Limite: Não aplicar modelo de robô cirúrgico ao doméstico sem calibração própria; estudo apenas conceitual e tabular.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): TENSÃO/CABOS-TENDÕES: simulador de regressão de ida/volta com curvas independentes e dados sintéticos, sem valores de hardware.
- Hipótese (não comprovada): A variável de histórico pode explicar inconsistências de posição de garras sem atribuí-las a erro do motor.
- ID da fonte: `fonte:8d36f82e0c34a1924ecdd3c1`

### 7. Transmissão acoplada e histerese
- Fonte: [Soft Pneumatic Gripper With a Tendon-Driven Soft Origami Pump (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7274494/)
- Evidência: experimento_relato_indexado. O estudo relata atrasos entre entrada do mecanismo e resposta fluídica, e limitações operacionais em ensaios de frequência, mostrando que não se deve igualar comando a deslocamento.
- Direitos: Artigo primário indexado em PMC; abertura integral bloqueada por CAPTCHA, sem tentar contornar; licença não reconfirmada. Somente link e resumo.
- Limite: Sem receitas de bomba, pressão ou construção; resultados dependem da montagem experimental.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): MÉTRON/AFERIDOR: análise offline de séries com atraso, falha de sensor e unidade ausente; diferença entre resposta e comando.
- Hipótese (não comprovada): Uma auditoria temporal da transmissão identifica atraso melhor que comparação de uma amostra.
- ID da fonte: `fonte:0e77e8196bbd14d4d866728f`

