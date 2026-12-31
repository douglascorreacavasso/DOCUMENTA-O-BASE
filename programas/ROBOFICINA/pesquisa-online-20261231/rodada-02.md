# ROBOFICINA — Rodada 02 — Dobradiças flexíveis, subatuação e materiais estruturais

Pesquisa primária consultiva de 31/12/2026. 7 referências vinculadas neste programa, compartilhadas entre programas sem duplicar contagem. Nenhum teste físico, modelo alterado, treino ou pré-processamento final executado.

## Flexibilidade distribuída
- Referência: [Chang et al. (2019), On Alternative Uses of Structural Compliance](https://www.frontiersin.org/journals/neurorobotics/articles/10.3389/fnbot.2019.00091/full) — `fonte:20fe66c7525b3b149081f653`.
- Evidência (experimento): Os ensaios com dedos e superfícies conformáveis distinguem flexibilidade das juntas, das almofadas e do caminho do tendão; são escolhas independentes.
- Direitos: Artigo primário, acesso aberto; licença específica não reconfirmada. Somente referência e paráfrase autoral.
- Limite: Não generalizar estabilidade para todos os objetos, nem inferir força segura a partir da aparência.
- Aplicação proposta: BIELA/PRANCHETA: representação separada de zonas de flexão; AFERIDOR: comparar métrica de contato em cenas sintéticas com a mesma geometria.
- Hipótese não comprovada: A decomposição em zonas melhora avaliação de contato em robôs domésticos virtuais.

## Flexão monolítica
- Referência: [Mutlu et al. (2016), 3D Printed Flexure Hinges for Soft Monolithic Prosthetic Fingers](https://journals.sagepub.com/doi/abs/10.1089/soro.2016.0026) — `fonte:20edf2aadb034779f8516b67`.
- Evidência (experimento_relato_resumo): O trabalho confronta simulação e bancada para formatos de dobradiça impressa, registrando que a resposta depende da geometria e do material.
- Direitos: Resumo público do editor; texto integral restrito, sem licença de fabricação. Somente referência e paráfrase autoral.
- Limite: Resumo não permite reconstruir geometrias, parâmetros ou aplicação biomédica.
- Aplicação proposta: PRANCHETA: taxonomia de hinge morphology; AFERIDOR: exigir curva experimental/identificação de material antes de estimativa mecânica.
- Hipótese não comprovada: Uma biblioteca de formas abstratas evita tratar junta flexível como revoluta ideal.

## Rigidez geométrica variável
- Referência: [Mohammadi et al. (2023), A bioinspired 3D-printable flexure joint with cellular mechanical metamaterial architecture](https://accscience.com/journal/IJB/9/3/10.18063/ijb.696) — `fonte:8f7b4cd3c91efb6ed74016f3`.
- Evidência (experimento): Os autores obtêm respostas de flexão distintas com arquitetura celular heterogênea usando um material flexível, com demonstrações de manipulação de itens deformáveis.
- Direitos: CC BY 4.0 indicado no artigo; CAD/arquivos de fabricação não licenciados por inferência. Somente referência e paráfrase autoral.
- Limite: Não transferir parâmetros geométricos ou a rigidez medida para materiais e impressoras do usuário.
- Aplicação proposta: PRANCHETA: atributo rigidez por região; AFERIDOR: rejeitar ficha sem curva, lote e orientação do material.
- Hipótese não comprovada: Caracterização por resposta é mais útil que classificar toda peça como rígida ou mole.

## Biestabilidade e deformação
- Referência: [Mouazé e Birglen (2022), Bistable compliant underactuated gripper for the gentle grasp of soft objects](https://www.sciencedirect.com/science/article/abs/pii/S0094114X21004067) — `fonte:5844b7ff16bf3d454db4082c`.
- Evidência (experimento_relato_resumo): A pesquisa usa um mecanismo com dois estados preferidos e avalia interação com frutas e legumes, buscando reduzir deformação do objeto.
- Direitos: Resumo público do editor; licença/artefatos não confirmados. Somente referência e paráfrase autoral.
- Limite: Os estados de energia não garantem estabilidade ou segurança de soltar; sem replicação de projeto.
- Aplicação proposta: CAME/BIELA: estado abstrato de configuração; AFERIDOR: cenário virtual de soltura e deformação, com estado desconhecido como hold.
- Hipótese não comprovada: A energia elástica pode ser um descritor de risco de transição, não só de aderência.

## Subatuação e graus de liberdade
- Referência: [Bosio, Junge e Hughes (2022), Scalable Fabrication and Actuation of a Human Inspired Hand](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.878111/full) — `fonte:047a528d49c861bdc51a86ef`.
- Evidência (experimento_modelagem): Os autores comparam trajetórias de dedos flexíveis com o modelo e mostram que configurações acessíveis durante transição não são necessariamente sustentáveis em repouso.
- Direitos: CC BY explicitamente confirmado no artigo; sem reprodução de figuras/CAD. Somente referência e paráfrase autoral.
- Limite: Há desacordo experimental e histerese; não inferir controlabilidade total.
- Aplicação proposta: TENSÃO/CABOS-TENDÕES: estado discreto conceitual, alcance sustentável versus transitório em dados simulados; PRANCHETA: anotar acoplamento.
- Hipótese não comprovada: Separar alcance transitório de postura estável reduz propostas aparentemente funcionais.

## Modularidade e subatuação
- Referência: [Ma et al. (2013), A Modular, Open-Source 3D Printed Underactuated Hand](https://www.eng.yale.edu/grablab/pubs/ma_icra2013.pdf) — `fonte:0e41cd38cfade441159eec49`.
- Evidência (experimento): A mão experimental tem componentes modulares, juntas complacentes e número reduzido de recursos de atuação; o grupo apresenta uma plataforma de abstração das peças.
- Direitos: PDF do grupo de pesquisa; artigo disponível; licença específica de CAD não validada. Somente referência e paráfrase autoral.
- Limite: A palavra open-source no título não confirma termos de cada arquivo nem desempenho em tarefas domésticas.
- Aplicação proposta: PRANCHETA: BOM conceitual, uma ficha por componente e versão, interface com identidade e compatibilidade declaradas; teste de ausência de peça.
- Hipótese não comprovada: A modularidade de documentação pode identificar componentes incompatíveis sem copiar modelos existentes.

## Complacência distribuída e precisão
- Referência: [Design and static testing of a compact distributed-compliance gripper based on flexure motion (2016)](https://www.sciencedirect.com/science/article/pii/S164496651630036X) — `fonte:62cf2a243bd4732396f45e5f`.
- Evidência (experimento_relato_resumo): O estudo explora deformação em regiões flexíveis distribuídas para minimizar problemas de folga e atrito típicos de juntas rígidas; há avaliação estática.
- Direitos: Resumo público do editor; licença não confirmada. Somente referência e paráfrase autoral.
- Limite: Ensaio estático não certifica fadiga, impactos, vida útil ou tolerância do robô completo.
- Aplicação proposta: AFERIDOR: campos separados repetibilidade, folga, resposta estática, fadiga não medida; teste de ficha incompleta.
- Hipótese não comprovada: Um resultado estático positivo não deve ser promovido como prova dinâmica.

## Controle
A relação conceito→motor é uma indicação de revisão, não integração, implementação ou prova de operação. Conjunto de evidências e critérios gerais: [rodada 02](../../../projetos-em-planejamento/pesquisa-online-20261231/rodada-02.md). Não replicar geometria/receita ou arquivo, não usar atuadores reais, e não tratar evidência de laboratório como segurança doméstica.
