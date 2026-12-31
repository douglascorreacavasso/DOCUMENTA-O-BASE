# Rodada 02 — Dobradiças flexíveis, subatuação e materiais estruturais

30/12–31/12/2026 — pesquisa online; 7 fontes primárias distintas; observações autorais, sem reprodução de artefatos.

## Síntese e limites
Separar geometria, material, força observada e estado de articulação. Comparar, somente em dados virtuais, uma articulação rígida ideal versus uma ficha de material com flexibilidade declarada. Critério de rejeição: não há curva medida, há interferência no domínio ou o resultado não permanece estável. Não criar malha, peça de hardware, relação torque/carga nominal ou gabarito de fabricação.

### 1. Flexibilidade distribuída
- Fonte: [Chang et al. (2019), On Alternative Uses of Structural Compliance](https://www.frontiersin.org/journals/neurorobotics/articles/10.3389/fnbot.2019.00091/full)
- Evidência: experimento. Os ensaios com dedos e superfícies conformáveis distinguem flexibilidade das juntas, das almofadas e do caminho do tendão; são escolhas independentes.
- Direitos: Artigo primário, acesso aberto; licença específica não reconfirmada. Somente link e resumo.
- Limite: Não generalizar estabilidade para todos os objetos, nem inferir força segura a partir da aparência.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): BIELA/PRANCHETA: representação separada de zonas de flexão; AFERIDOR: comparar métrica de contato em cenas sintéticas com a mesma geometria.
- Hipótese (não comprovada): A decomposição em zonas melhora avaliação de contato em robôs domésticos virtuais.
- ID da fonte: `fonte:20fe66c7525b3b149081f653`

### 2. Flexão monolítica
- Fonte: [Mutlu et al. (2016), 3D Printed Flexure Hinges for Soft Monolithic Prosthetic Fingers](https://journals.sagepub.com/doi/abs/10.1089/soro.2016.0026)
- Evidência: experimento_relato_resumo. O trabalho confronta simulação e bancada para formatos de dobradiça impressa, registrando que a resposta depende da geometria e do material.
- Direitos: Resumo público do editor; texto integral restrito, sem licença de fabricação. Somente link e resumo.
- Limite: Resumo não permite reconstruir geometrias, parâmetros ou aplicação biomédica.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): PRANCHETA: taxonomia de hinge morphology; AFERIDOR: exigir curva experimental/identificação de material antes de estimativa mecânica.
- Hipótese (não comprovada): Uma biblioteca de formas abstratas evita tratar junta flexível como revoluta ideal.
- ID da fonte: `fonte:20edf2aadb034779f8516b67`

### 3. Rigidez geométrica variável
- Fonte: [Mohammadi et al. (2023), A bioinspired 3D-printable flexure joint with cellular mechanical metamaterial architecture](https://accscience.com/journal/IJB/9/3/10.18063/ijb.696)
- Evidência: experimento. Os autores obtêm respostas de flexão distintas com arquitetura celular heterogênea usando um material flexível, com demonstrações de manipulação de itens deformáveis.
- Direitos: CC BY 4.0 indicado no artigo; CAD/arquivos de fabricação não licenciados por inferência. Somente link e resumo.
- Limite: Não transferir parâmetros geométricos ou a rigidez medida para materiais e impressoras do usuário.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): PRANCHETA: atributo rigidez por região; AFERIDOR: rejeitar ficha sem curva, lote e orientação do material.
- Hipótese (não comprovada): Caracterização por resposta é mais útil que classificar toda peça como rígida ou mole.
- ID da fonte: `fonte:8f7b4cd3c91efb6ed74016f3`

### 4. Biestabilidade e deformação
- Fonte: [Mouazé e Birglen (2022), Bistable compliant underactuated gripper for the gentle grasp of soft objects](https://www.sciencedirect.com/science/article/abs/pii/S0094114X21004067)
- Evidência: experimento_relato_resumo. A pesquisa usa um mecanismo com dois estados preferidos e avalia interação com frutas e legumes, buscando reduzir deformação do objeto.
- Direitos: Resumo público do editor; licença/artefatos não confirmados. Somente link e resumo.
- Limite: Os estados de energia não garantem estabilidade ou segurança de soltar; sem replicação de projeto.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): CAME/BIELA: estado abstrato de configuração; AFERIDOR: cenário virtual de soltura e deformação, com estado desconhecido como hold.
- Hipótese (não comprovada): A energia elástica pode ser um descritor de risco de transição, não só de aderência.
- ID da fonte: `fonte:5844b7ff16bf3d454db4082c`

### 5. Subatuação e graus de liberdade
- Fonte: [Bosio, Junge e Hughes (2022), Scalable Fabrication and Actuation of a Human Inspired Hand](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.878111/full)
- Evidência: experimento_modelagem. Os autores comparam trajetórias de dedos flexíveis com o modelo e mostram que configurações acessíveis durante transição não são necessariamente sustentáveis em repouso.
- Direitos: CC BY explicitamente confirmado no artigo; sem reprodução de figuras/CAD. Somente link e resumo.
- Limite: Há desacordo experimental e histerese; não inferir controlabilidade total.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): TENSÃO/CABOS-TENDÕES: estado discreto conceitual, alcance sustentável versus transitório em dados simulados; PRANCHETA: anotar acoplamento.
- Hipótese (não comprovada): Separar alcance transitório de postura estável reduz propostas aparentemente funcionais.
- ID da fonte: `fonte:047a528d49c861bdc51a86ef`

### 6. Modularidade e subatuação
- Fonte: [Ma et al. (2013), A Modular, Open-Source 3D Printed Underactuated Hand](https://www.eng.yale.edu/grablab/pubs/ma_icra2013.pdf)
- Evidência: experimento. A mão experimental tem componentes modulares, juntas complacentes e número reduzido de recursos de atuação; o grupo apresenta uma plataforma de abstração das peças.
- Direitos: PDF do grupo de pesquisa; artigo disponível; licença específica de CAD não validada. Somente link e resumo.
- Limite: A palavra open-source no título não confirma termos de cada arquivo nem desempenho em tarefas domésticas.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): PRANCHETA: BOM conceitual, uma ficha por componente e versão, interface com identidade e compatibilidade declaradas; teste de ausência de peça.
- Hipótese (não comprovada): A modularidade de documentação pode identificar componentes incompatíveis sem copiar modelos existentes.
- ID da fonte: `fonte:0e41cd38cfade441159eec49`

### 7. Complacência distribuída e precisão
- Fonte: [Design and static testing of a compact distributed-compliance gripper based on flexure motion (2016)](https://www.sciencedirect.com/science/article/pii/S164496651630036X)
- Evidência: experimento_relato_resumo. O estudo explora deformação em regiões flexíveis distribuídas para minimizar problemas de folga e atrito típicos de juntas rígidas; há avaliação estática.
- Direitos: Resumo público do editor; licença não confirmada. Somente link e resumo.
- Limite: Ensaio estático não certifica fadiga, impactos, vida útil ou tolerância do robô completo.
- Programas: ROBOFICINA, MOTRIZ.
- Teste proposto (não executado): AFERIDOR: campos separados repetibilidade, folga, resposta estática, fadiga não medida; teste de ficha incompleta.
- Hipótese (não comprovada): Um resultado estático positivo não deve ser promovido como prova dinâmica.
- ID da fonte: `fonte:62cf2a243bd4732396f45e5f`

