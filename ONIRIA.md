# ONÍRIA — Motor de Imaginação Preditiva

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV68%20-%20ON%C3%8DRIA/INV68-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20ON%C3%8DRIA.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV68 - ONÍRIA](imagens-dos-programas/INV68%20-%20ON%C3%8DRIA/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (esfera do presente, anel incompleto e ramificações dos futuros) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.

**Autor e idealizador: Douglas Corrêa Cavasso.**  
**Identificação conceitual: 1.2. Prioridade: altíssima. Revisão: 17/12/2026.**  
Repositório próprio pretendido: `ONIRIA-Motor-de-Imaginacao-Preditiva`. Autorização para publicação recebida. A consulta autenticada retornou 404 para esse nome e para ONIRIA; a conexão atual não oferece operação de criação de repositório. Código V0.5 preservado localmente em pacote candidato; não há publicação do código, release ou EXE homologado. Esta ficha é o registro documental no DOCUMENTA-O-BASE, não uma declaração de que o repositório próprio exista.

## 1. Objetivo e identidade
Aprender representações de ambientes, imaginar trajetórias condicionadas a ações, comparar consequências e validar previsões antes de recomendar decisões. Diferente de GÊNESIS (criação/evolução de alternativas) e de CAIN (experimentação criativa autônoma). Não é um LLM, não possui consciência e não garante acontecimentos futuros. Lema: Imaginar antes de agir. Experimentar antes de executar.
Aplicativo para computador, local por padrão, CPU/GPU conforme motor. Ícone original: esfera do presente, anel incompleto e ramificações dos futuros; PNG/SVG/ICO no pacote. Paleta: azul noite #090D1B, painéis #141C32, superfícies #19243B, ciano #62E5E1 para previsão, violeta #B6A0FF para imaginação, dourado #F0CB83 para observações/alertas, verde #82D9B3 e branco #EFF4FF. Referência funcional: Aim/MLflow para comparação, métricas e histórico; Webots para viewport, árvore de cena e inspetor; Scope para monitoramento. Interface própria, não fork literal. Objetivo final: janela desktop Windows com ícone único e instalador EXE/MSI único, atualização e rollback. Atualmente Python + navegador local; index de raiz é vitrine, não aplicação hospedada.

## 2. Arquitetura e fluxograma
```mermaid
flowchart TD
 A[Observações, estados e ações] --> B[Normalização e proveniência]
 B --> C[Modelo interno de mundo]
 C --> D[Imaginação condicionada a ações]
 D --> E[Futuros alternativos 1 a 16]
 E --> F[Planejamento, custo e risco]
 F --> G{Confiança suficiente?}
 G -->|Não| H[Abstenção ou novas observações]
 G -->|Sim| I[Validação em simulador independente]
 I --> J[Comparar previsão e observação]
 J --> K[Memória separada por origem]
 K --> L[Recalibração e treino candidato]
 L --> M{Regressão e licença aprovadas?}
 M -->|Sim| C
 M -->|Não| N[Preservar checkpoint anterior]
 H --> B
```
Fluxo pretendido completo; aprendizagem contínua e promoção automática ainda não implementadas. O atual simulador é sintético, não execução física. Não misturar latentes incompatíveis: adaptadores traduzem estados, ações, unidades, recompensas, limites e origens. Workers separados para JAX/PyTorch e simuladores; orquestrador local, filas com limites de recursos, cancelamento/timeout, hashes de modelos/datasets, contratos versionados e registros reproduzíveis. Resultados imaginados, hipóteses, observações em simulador e observações reais ficam separados. Promoção de modelo apenas após validação independente e possibilidade de rollback.

## 3. Módulos
ONI-01 percepção/ingestão; 02 modelo de mundo; 03 imaginação; 04 futuros alternativos; 05 previsão temporal; 06 causalidade; 07 contrafactuais; 08 física; 09 comportamento; 10 planejamento; 11 riscos; 12 hipóteses; 13 sonhos computacionais; 14 memória; 15 validação; 16 metacognição; 17 evolução neural; 18 SDK/API; 19 laboratório visual; 20 auditoria. Parcialmente operacionais em domínio sintético: 02–05, 07–08, 10–11, 13–16, 18–20; ingestão multimodal, causalidade formal, comportamento e evolução contínua permanecem planejados. Sonhos atuais geram objetivos e simulam experiências, não alteram automaticamente pesos.

## 4. Bancadas
12 na V0.5: central de imaginação; futuros; sonhos; mundo experimental; mundo 2D aprendido; editor de mundos; modelos e treinamento; causalidade e hipóteses; memória e projetos; validação e metacognição; integrações e motores; arquitetura e modo aula. Bancadas de causalidade e treinamento são parcialmente informativas. Evolução: editor 3D, física avançada, comportamento multiagente, imaginação visual, rede neural viva, gestão de projetos, modo aula interativo e supervisão de treinamento. Preservar as abas existentes e evitar regressões.

## 5. Matriz de tecnologias (39 candidatos)
P0 = primeira onda; P1 = complementar; P2 = opcional; P3 = referência. Catálogo de pesquisa, não lista de dependências instaladas.
| Candidato | Fonte | Emprego | Prioridade |
|---|---|---|---|
| DreamerV3 | https://github.com/danijar/dreamerv3 | RSSM, política por imaginação, núcleo científico alvo | P0 |
| TD-MPC2 | https://github.com/nicklashansen/tdmpc2 | Planejamento contínuo | P0 |
| MBRL-Lib | https://github.com/facebookresearch/mbrl-lib | Dinâmicas probabilísticas | P1 |
| LightZero | https://github.com/opendilab/LightZero | Busca em árvores | P1 |
| V-JEPA 2 | https://github.com/facebookresearch/vjepa2 | Representação visual preditiva | P1 |
| DINO-WM | https://github.com/gaoyuezhou/dino_wm | Planejamento visual | P1 |
| JEPA-WMS | https://github.com/facebookresearch/jepa-wms | Benchmark visual | P1 |
| DIAMOND | https://github.com/eloialonso/diamond | Imaginação por difusão | P2 |
| PyTorch World | https://github.com/latent-horizon/pytorch-world | Candidato a interface de modelos; verificar maturidade | P2 |
| Gymnasium | https://gymnasium.farama.org/ | Contrato de ambientes | P0 |
| MuJoCo | https://mujoco.readthedocs.io/ | Física e contato | P0 |
| dm_control | https://github.com/google-deepmind/dm_control | Controle experimental | P1 |
| Webots | https://cyberbotics.com/ | Simulação e referência de interface | P1 |
| Gazebo | https://gazebosim.org/ | Robótica e sensores | P2 |
| ManiSkill | https://www.maniskill.ai/ | Manipulação | P2 |
| LeRobot | https://github.com/huggingface/lerobot | Dados e ações | P1 |
| MiniGrid | https://github.com/Farama-Foundation/Minigrid | Benchmark discreto | P0 |
| PettingZoo | https://github.com/Farama-Foundation/PettingZoo | Multiagentes | P2 |
| OMSimulator | https://github.com/OpenModelica/OMSimulator | Cossimulação | P2 |
| DoWhy | https://www.pywhy.org/dowhy/ | Inferência causal sob hipóteses explícitas | P1 |
| River | https://github.com/online-ml/river | Aprendizado incremental | P1 |
| MAPIE | https://mapie.readthedocs.io/ | Calibração | P0 |
| pyribs | https://pyribs.org/ | Diversidade de alternativas | P1 |
| Optuna | https://optuna.org/ | Hiperparâmetros | P1 |
| Hypothesis | https://github.com/HypothesisWorks/hypothesis | Testes de propriedades | P0 |
| Aim | https://github.com/aimhubio/aim | Comparação de experimentos | P0 |
| MLflow | https://mlflow.org/ | Registro e linhagem | P1 |
| Scope | https://github.com/danijar/scope | Logs Dreamer | P0 |
| Qt for Python | https://doc.qt.io/qtforpython-6/ | Shell desktop | P1 |
| FMPy | https://pypi.org/project/FMPy/ | FMUs confiáveis | P2 |
| OpenModelica | https://openmodelica.org/ | Engenharia física | P2 |
| FMI | https://fmi-standard.org/ | Padrão de intercâmbio | P2 |
| NetLogo BehaviorSpace | https://docs.netlogo.org/behaviorspace | Multiagentes em lote | P2 |
| PETS | https://proceedings.neurips.cc/paper/2018/hash/3de568f8597b94bda53149c7d7f5958c-Abstract.html | Incerteza probabilística | P1 |
| TD-MPC2 Models | https://www.tdmpc2.com/models | Checkpoints por tarefa | P0 |
| JAX | https://docs.jax.dev/en/latest/installation.html | Runtime neural | P0 |
| Genie 3 | https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/ | Referência científica, não dependência aberta confirmada | P3 |
| LeRobot Datasets | https://huggingface.co/docs/lerobot/index | Dados sujeitos à licença específica | P1 |
| MuJoCo Studio | https://mujoco.readthedocs.io/ | Referência de editor, confirmar disponibilidade | P2 |

Fundamentação: DreamerV3, Hafner et al., Nature 2025, https://www.nature.com/articles/s41586-025-08744-2. Código DreamerV3/TD-MPC2/V-JEPA2 MIT e MuJoCo Apache-2.0 conforme leitura anterior das licenças. Confirmar commit exato, termos de pesos/dados, SBOM e dependências antes de distribuição. Demais candidatos requerem auditoria, incluindo verificação de disponibilidade dos menos maduros. Não copiar assets/marcas de terceiros. Não executar FMUs desconhecidas sem isolamento. Licença própria pendente. Cruzamento: DreamerV3 + TD-MPC2 (imaginação/planejamento); PETS + MAPIE (incerteza/calibração); MuJoCo + Gymnasium (validação); V-JEPA2 + DINO-WM (visual); LightZero + pyribs (alternativas); DoWhy + HEUREKA (causalidade); River + MNEMOS (aprendizagem); Aim + Scope + MLflow (monitoramento); FMI + OpenModelica (engenharia). Cada motor terá adaptador independente, não fusão arbitrária de pesos.

## 6. Ecossistema próprio
Beneficiários prioritários: CAIN (modificações virtuais), BIM/NERAEL (consequências de decisões), ROBOFICINA (trajetórias em simulador), PLAYER (interações e mecânicas), Mesa3D (transformações). GÊNESIS/MORFOGÊNESE/XODÓ criam possibilidades; PRÁXIS/CINÉTICA/MATERIA/HEFESTO simulam movimentos e materiais; OTA/OCROTA/VOTRA/ÍRIS/MIMESIS fornecem percepção; MRC/MCRF/HIP investigam padrões e regras; MNEMOS guarda aprendizados; HEUREKA investiga hipóteses; CERBERUS valida; ÂNIMA/Studio Games predizem comportamentos; ORIGAMI investiga dobraduras; Arquiteto Infinity/RIP Studio avaliam estratégias; ÁGORA/ATLAS/TÊMIS experimentam alternativas e riscos. Nenhuma conexão externa homologada; SDK local é base para integração. Não autorizar ações físicas automaticamente.

## 7. Histórico e resultados
- V0.1: modelo linear, 3 bancadas, 9 testes históricos.
- V0.2: ensemble próprio de cinco MLPs, 4.800 transições sintéticas, checkpoint NPZ, CEM, memória SQLite, SDK e seis bancadas; 20 testes. MAE histórico 0,02062 contra 0,53044 de persistência no ambiente sintético; cobertura marginal 86,68% abaixo de 90%. Não é DreamerV3.
- V0.3: 10 bancadas e API loopback com token e checagem de origem; referência funcional Aim/MLflow/Webots; 39 candidatos documentados.
- V0.4: 11 bancadas, dois mapas tabulares conhecidos, 660 transições; 200/200 trajetórias em mapas integralmente observados, zero colisão durante verificação. Cobertura conjunta CEM experimental 83,59% contra 53,13% anterior, abaixo de 90%; não promovida. 34 testes históricos; adaptadores Gymnasium/MiniGrid preparados, não instalados.
- V0.5 (desenvolvimento local nesta rodada): editor de mapa 2D (3–12 células por lado, # e .), exploração por fronteira de estados já observados, orçamento 0–576, até 16 alternativas, horizonte 1–40, abstenção quando desconhecido, verificação por mapa com hash SHA-256. API /api/adaptive/predict e /api/adaptive/verify. Observações de exploração, hipóteses e verificação armazenadas com origem separada. O simulador permite reset em estados observados; cada rodada reaprende do zero, sem transferência entre mapas. Mesmo banco events-v04.sqlite para continuidade (backup recomendado). 44/44 testes unitários executados na rodada atual; teste HTTP via urllib com previsão/validação/persistência, 48 transições e 3 eventos no caso ensaiado; sintaxe JS validada. Não houve homologação de cliques, captura nova, testes de robôs, 3D ou integração DreamerV3. Evidências anteriores mantidas e rotuladas por versão. Busca limitada: abstenção não prova impossibilidade.
- Publicação: não existe repositório próprio acessível pela conexão consultada; ferramenta de criação indisponível. Pacote local candidato V0.5 preservado. Sem release nem instalador compilado.

## 8. Estrutura e execução
Python 3.11+ / NumPy; `python -m pip install -r requirements.txt`, `python studio.py`; `python -m unittest discover -s tests -v`. Serviço apenas 127.0.0.1 com token local e verificação de origem. Dados SQLite fora do código, variável ONIRIA_DATA. Arquivos: engine.py, predictive.py, sdk.py, worlds.py, adaptive.py, adapters.py, studio.py, ui/, assets/, models/, tests/, docs/, evidence/, installer/, index.html. NPZ sem pickle; usar apenas checkpoints confiáveis. Receitas de instalação Windows não compiladas. Sem hospedagem externa, nem chaves/API publicadas. Requisitos definitivos ainda a aferir; máquina alvo 12 GB VRAM/32 GB RAM, modos 1/4/8/16 trajetórias, workers pesados seletivos. JAX CUDA Windows requer avaliação de WSL2; não prometer GPU nativa sem teste.

## 9. Rodadas de desenvolvimento e aceite
1. Preservar versão base e criar repositório próprio quando permitido; documentação e index. 2. Testar editor, geração de mapas inéditos, aprendizagem incremental e drift; não promover resultado de mapa conhecido a generalização. 3. Auditar licenças/pinar dependências, integrar Gymnasium/MiniGrid com smoke tests e benchmarks. 4. DreamerV3 em worker JAX, treino/checkpoint e comparação com baselines sob mesmas tarefas/seeds. 5. TD-MPC2/PETS, calibração conjunta em trajetórias selecionadas. 6. MuJoCo e 3D; separar observação física de simulação. 7. V-JEPA/DINO-WM/DIAMOND e modelos visuais opcionais. 8. Causalidade, comportamento, hipóteses, sonhos e aprendizagem recursiva com validação. 9. Integrações do ecossistema por contratos e permissões. 10. Shell nativo, modo aula, testes de navegação/acessibilidade, capturas reais, stress e regressão. 11. Instalador Windows único com atualização, backup, migração e rollback; testes em máquina limpa, assinatura e release. 12. Homologação PTSA e documentação cumulativa.
Critérios: preservar versões, comparar contra baseline forte e holdout, cobertura conjunta nominal 90% com avaliação independente e largura aceitável; detectar extrapolação/abster-se; validação separada; desempenho/recursos medidos; zero atuação física não autorizada; não alegar garantia universal. Aplicar [Protocolo Universal](PROTOCOLO.md) e [PTSA](PTSA_PROTOCOLO_V1.0.md). O registro não declara conformidade integral. Nenhuma numeração sequencial nova do portfólio foi presumida.

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 68

1. Empacotar como plugin do Ateliê de Motores (contrato de entrada/saída, parâmetros, testes). Por quê: pedido direto: um programa de motores, não uma tela por motor
2. Publicar no GitHub o código que hoje está só no PC/DOCUMENTA-O-BASE. Por quê: o repositório está vazio
3. Publicar o código local (V0.4/V0.5) no repositório. Por quê: README/ficha dizem que existe localmente
4. Definir interface e primeira tela. Por quê: sem tela
5. Integração com MNEMOS e o grafo do Nerael. Por quê: são motores do ecossistema

### Da análise da estrutura do código

1. **Alta.** Achar o código no seu PC e enviar. Por quê: Consta só como 'pacote local'.
