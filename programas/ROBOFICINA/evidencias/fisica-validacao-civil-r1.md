# ROBOFICINA · evidência física civil · suplemento R1

Escopo: documentação e validação offline para robôs domésticos e de bancada com objetos inertes, sem controle físico, firmware, arma, alvo, dados pessoais, compra ou instrução de fabricação. Pesquisa consultada em 31/12/2026. 15 links de fontes primárias externas e uma referência cruzada FDM; não afirmar 15 novas URLs no índice global, nem incorporar, treinar ou atribuir homologação. Licença por obra verificada apenas onde indicada. Não redistribuir CAD, figuras, bancos ou textos protegidos.

## Separação de evidência

- **Fonte de catálogo**: valores nominais, condições, tolerâncias declaradas; stall extrapolado não é medição, limite contínuo ou instrução de ensaio. Desconhecido permanece nulo. Sem dimensão ou corrente térmica admitida por aproximação.
- **Referência acadêmica publicada**: grandeza, unidade e contexto reportados pelo autor, não validação independente deste projeto. Dados brutos ausentes não permitem recalcular o resultado.
- **Modelo virtual**: parâmetros, hipóteses, revisão, unidades, versão do solver e ambiente. Contato deve preservar par de materiais, condição superficial e geometria, sem coeficiente universal.
- **Própria medição futura**: requer identificação de peça/lote, instrumento e calibração, referência externa, condições e rastreabilidade, incerteza e revisão profissional. O registro ou simulação não aprova projeto.
- **SIL/mock** verifica contrato de integração, estados e comunicação; HIL exigiria controlador real e planta simulada em tempo real, sob avaliação profissional/isolamento. Este pacote só descreve etapas. Não executar HIL, dispositivo ou rotinas de atuação. Testes de falha serão somente simulações de dados.
- **Bancada futura**, se autorizada e qualificada: comparar observações com previsões do mesmo modelo/versão, ambiente e condições, sem usar o conjunto de ajuste como teste. Não declarar comportamento no mundo real sem medição independente e revisão de segurança.

## Fontes e limites

- **nist_accuracy** — [NIST](https://www.nist.gov/publications/helping-robots-stay-target). Repetição de pose não demonstra acurácia absoluta; ambas precisam de referência independente. Direitos/uso: cite_only.
- **nist_tolerance** — [NIST](https://www.nist.gov/publications/tolerances-and-uncertainty-robotic-systems). Troca de requisitos de tolerância e incerteza de medição entre projeto, processo e inspeção. Direitos/uso: cite_only.
- **nist_assembly** — [NIST](https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly). Tarefas de montagem permitem separar características da peça e condições do ensaio da pontuação. Direitos/uso: cite_only_no_assets.
- **nist_grasp** — [NIST](https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/grasping). Ensaios de dedos e de mão podem ser avaliados independentemente de braço/percepção; instrumento independente estabelece referência externa. Direitos/uso: cite_only_no_assets.
- **nist_soft** — [NISTIR 8508](https://www.nist.gov/publications/fy24-soft-robotics-report). Materiais flexíveis levantam problemas específicos de metrologia; documentar amostra, instrumento e método, sem inferir módulo de Shore. Direitos/uso: cite_only.
- **nist_fullpose** — [NIST 2022](https://www.nist.gov/publications/using-full-pose-measurement-serial-robot-calibration). Simulações indicaram redução de erro angular ao calibrar com pose completa; não confundir com prova experimental. Direitos/uso: cite_only.
- **nist_hybrid** — [NIST 2021](https://www.nist.gov/publications/unified-parameterization-and-calibration-serial-parallel-and-hybrid-manipulators). Estudo de manipulador híbrido de precisão industrial reportou valores RMS pós-calibração; apenas referência naquele equipamento. Direitos/uso: cite_only.
- **nist_data** — [NIST mds2-3049](https://catalog.data.gov/dataset/data-for-estimating-uncertainty-in-robot-kinematics-and-pose-measurements-with-expectation). Catálogo público descreve estimação e validação de incerteza; acesso ao landing JS não forneceu arquivos nesta rodada. Direitos/uso: NIST-license-linked; metadata-only; raw not acquired.
- **franka** — [Franka Friction Identification Dataset](https://github.com/taraknezevic/franka-friction-identification-dataset/blob/main/README.md). Configurações diferentes por partição, trajetórias de referência, parâmetros estimados; não são todos pares medidos posteriori. Sem extrair dados brutos nesta rodada. Direitos/uso: CC-BY-4.0 per README; metadata-only; cite submitter; submission not accepted-proof.
- **modern_robotics** — [Northwestern Modern Robotics, 8.9](https://modernrobotics.northwestern.edu/nu-gm-book-resource/8-9-actuation-gearing-and-friction/). Transmissão mecânica inclui relações cinemáticas, inércias equivalentes e perdas; relação ideal não atesta eficiência ou folga. Direitos/uso: cite_only.
- **mujoco_compute** — [MuJoCo](https://mujoco.readthedocs.io/en/stable/computation.html). Contato e fricção mudam com modelo, parâmetros e cone; solver precisa ser declarado e não dá coeficiente universal. Direitos/uso: cite_only.
- **mujoco_model** — [MuJoCo](https://mujoco.readthedocs.io/en/latest/modeling.html). Parâmetros do contato e resposta dependem de geometria, carga e dinâmica; medir deslizamento e documentar timestep. Direitos/uso: cite_only.
- **ros_mock** — [ros2_control Humble](https://control.ros.org/humble/doc/ros2_control/hardware_interface/doc/mock_components_userdoc.html). Mock substitui componente real e testa integração de interfaces, não valida física nem controlador físico. Direitos/uso: cite_only.
- **mathworks_hil** — [MathWorks](https://www.mathworks.com/help/simulink/slref/simulink-concepts-model-development-processes.html). HIL combina controlador físico e planta simulada em tempo real; SIL e HIL têm evidência diferente. Não conectar hardware neste candidato. Direitos/uso: cite_only.
- **pololu_ref** — [Pololu 2367](https://www.pololu.com/product/2367/specs). Referência de especificação nominal de motor comercial 6 V; valores extrapolados de stall não são ensaio seguro nem limite contínuo. Inconsistência dimensional 25/26 mm: hold. Direitos/uso: public technical fact only; no images, price, CAD or license grant.
- **fdm_cross** — [Suplemento próprio FDM R1](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/candidate/roboficina-fdm-evidence-20261231/programas/ROBOFICINA/evidencias/fdm-tolerancias-r1.md). Consultar FDM R1/R2/R3 para tolerâncias e corpos de prova; não duplicar nem importar aqui. Direitos/uso: own candidate; independent sibling branch.

## Referências quantitativas

- ref-voltage: 6 V, nominal. Contexto: Pololu 2367, nominal 6 V, catálogo, não calibração local; incerteza: não fornecida neste recorte.
- ref-no-load-speed: 220 rpm, nominal. Contexto: Pololu 2367, nominal 6 V, catálogo, não calibração local; incerteza: {"type":"vendor_typical_relative_range","fraction":0.2}.
- ref-no-load-current: 0.07 A, nominal. Contexto: Pololu 2367, nominal 6 V, catálogo, não calibração local; incerteza: {"type":"vendor_typical_relative_range","fraction":0.5}.
- ref-ratio: 100.37 1, nominal. Contexto: Pololu 2367, nominal 6 V, catálogo, não calibração local; incerteza: não fornecida neste recorte.
- ref-stall-torque: 0.94 kgf.cm, extrapolated. Contexto: Pololu 2367, nominal 6 V, catálogo, não calibração local; incerteza: não fornecida neste recorte.
- ref-stall-current: 0.67 A, extrapolated. Contexto: Pololu 2367, nominal 6 V, catálogo, não calibração local; incerteza: não fornecida neste recorte.
- ref-hybrid-pos: 91.1 um, published_aggregate. Contexto: NIST 2021, manipulador híbrido de componentes industriais de precisão, métrica após calibração; incerteza: não fornecida neste recorte.
- ref-hybrid-rot: 71.2 urad, published_aggregate. Contexto: NIST 2021, manipulador híbrido de componentes industriais de precisão, métrica após calibração; incerteza: não fornecida neste recorte.
- ref-nist-data-pos: 6.4 um, published_aggregate. Contexto: NIST mds2-3049, valor publicado no resumo do dataset; sem dados raw examinados; incerteza: não fornecida neste recorte.
- ref-nist-data-rot: 70.8 urad, published_aggregate. Contexto: NIST mds2-3049, valor publicado no resumo do dataset; sem dados raw examinados; incerteza: não fornecida neste recorte.
- ref-franka-conditions: 315 count, metadata. Contexto: Franka Panda, corpus de submissão RO-MAN 2026, valores do README; sem leitura dos CSVs; incerteza: não fornecida neste recorte.
- ref-franka-calibration: 420 count, metadata. Contexto: Franka Panda, corpus de submissão RO-MAN 2026, valores do README; sem leitura dos CSVs; incerteza: não fornecida neste recorte.
- ref-franka-validation: 105 count, metadata. Contexto: Franka Panda, corpus de submissão RO-MAN 2026, valores do README; sem leitura dos CSVs; incerteza: não fornecida neste recorte.

O README de Franka declara 315 configurações/condições, 420 trajetórias de referência para identificação e 105 separadas para validação; conjuntos de configurações c1–c9 e c10–c12 disjuntos. A licença CC BY 4.0 permite atribuição, porém não extraímos CSV/XLSX, nem tratamos referência de comando como medição adquirida; não importar parâmetro em outro robô. A fonte é material associado a uma submissão, não prova de aceitação/publicação revisada. A referência NIST mds2-3049 tem licença NIST declarada no catálogo; landing dinâmico não expôs raw. O motor 2367 tem tolerâncias típicas de velocidade e corrente; não inferir distribuição normal. O próprio texto dimensional do fabricante diverge entre 25 e 26 mm para o corpo, portanto manter hold.

## Contratos de integração propostos (não implementados)
1. Importador de conhecimento somente leitura: cada registro guarda fonte, versão, grandeza, unidade, tipo epistemológico, contexto, incerteza, identidade da peça e condição. Nunca substituir parâmetro existente por média bibliográfica.
2. Motor de simulação civil deve exportar a definição do modelo, convenção de coordenada/unidades, intervalo de amostragem e proveniência de cada grandeza; perdas/atrito/elasticidade/temperatura são desconhecidos quando não medidos. Validação de limites não é certificação física.
3. Avaliação: preservar erro sistemático, erro absoluto e RMS, acurácia e repetibilidade separados, cobertura, outliers e amostra; exigir referência independente. Converter unidades explicitamente e verificar partições. Não concluir robustez em ambiente físico por resultado ideal, pois dados sintéticos só verificam o método computacional.
4. Reuso do suplemento FDM em ramo próprio (outro agente), sem copiar registros e sem inferir E de dureza Shore ou folga universal.
5. HIL/documental: registrar degrau de maturidade (fixture virtual, SIL, HIL futuro, bancada futura), watchdog, latência, perdas de sinal, estado de erro, isolamento e restrições de segurança como requisitos, não comandos. Nenhuma automação de equipamento ou ação de risco.

## QA
21 controles executados no runtime V8 isolado; arquivo QA .mjs contém funções puras. A amostra fictícia prova que bias zero não significa ausência de erro: MAE 2/3, RMSE sqrt(2/3), sem unidade real. Segundo fixture artificial tem RMSE 0; continua NÃO sendo teste físico. 13 valores reportados e 16 referências incluindo 1 cruzamento, grafo rascunho 57 nós / 56 relações, todos com IDs no documento, sem treinamento/importação. As relações são documentalmente neutras e as fontes podem conflitar. Não promover para conhecimento operacional do ROBOFICINA sem validação específica.
