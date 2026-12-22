# PRÁXIS — Motor de Manipulação e Aprendizado Motor

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV69%20-%20PR%C3%81XIS/INV69-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20PR%C3%81XIS.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV69 - PRÁXIS](imagens-dos-programas/INV69%20-%20PR%C3%81XIS/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (pinça mecânica envolvendo esfera luminosa) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.

**Autor e idealizador:** Douglas Corrêa Cavasso. **Revisão:** 17/12/2026 — V0.4.0 candidata local. **Prioridade:** altíssima.
**Repositório pretendido:** `douglascorreacavasso/PRAXIS-Manipulacao-e-Aprendizado-Motor`. Busca e consulta direta retornaram ausência/404. O conector não oferece criação de repositórios; código ainda não publicado. Numeração definitiva reservada para revisão do índice.

## Objetivo
Transformar percepção, intenção e experiência em ação física: alcançar, segurar, levantar, empurrar, transportar, organizar, encaixar, montar e manipular objetos, por demonstração, planejamento e tentativa e erro. Adaptar habilidades a corpos diferentes e materiais rígidos/flexíveis. Separar controle motor de animação, percepção, física, memória e criatividade. Beneficiários: ROBOFICINA, VOTRA, CAIN, BIM, PLAYER; também XODÓ, Studio Games, ORIGAMI. Simulação apenas até homologação específica de hardware; nunca conectar atuadores automaticamente.

## Histórico e evidências
- V0.1: cinemática direta/inversa 2D, planejamento geométrico, obstáculos, memória SQLite, recuperação/exportação JSON; ícone original. Relatório anterior: 11 testes e 80 tentativas.
- V0.2: estrutura visual de 16 bancadas inspirada em Webots/RViz/LeRobot, navegação, comparação de estratégias, catálogo de 46 repositórios e 20 fontes; muitos módulos apenas estruturais. Nenhuma mesclagem efetiva de motores externos.
- V0.3: braço cinemático 3 eixos XYZ, carga esférica com gravidade/piso/atrito simplificado e saturação de força, câmera orbital, reprodução e exportação. Motor experimental próprio, não MuJoCo. Relatórios anteriores: 60 casos de estresse (24 transportes concluídos, 36 falhas físicas), 7 verificações de UI. Nesta revisão, baseline de 24 testes reexecutada e aprovada.
- V0.4: pré-validação quase estática de pinça com duas superfícies, abertura máxima/mínima, compressão elástica simplificada, limite de força normal, atritos individuais, áreas de contato, pressão admissível e fator de segurança; rejeita incompatibilidade geométrica, ausência de contato, pressão excessiva e margem de sustentação insuficiente. Integra com transporte experimental 3D por capacidade tangencial equivalente; API local POST /api/physics/grip e controles no laboratório físico. 37 testes unitários aprovados (24 regressão + 13 novos); sintaxe JS verificada. Não é solver físico de contato, dinâmica de dedos ou torque, nem homologação de robô. UI V0.4 ainda não homologada visualmente; instalador pendente.
- Pacote local conserva versões anteriores, fontes, testes, capturas históricas e documentação. Imagens de versões anteriores não comprovam operação de motores externos.

## Identidade visual
Ícone original: pinça mecânica envolvendo esfera luminosa; SVG, PNG e ICO nas fontes locais. Paleta: âmbar #F4B55B, ciano #59DFDC, grafite #0B131A, azul-petróleo #13212B, coral #E88B8E, branco polar #EAF3F5. Layout próprio: cabeçalho, navegação lateral, árvore/cenários, viewport orbital central, inspetor de propriedades, linha temporal, telemetria e console. Mimetismo estrutural, sem copiar marca, recursos ou código proprietário. Atualmente Python 3.11+ e navegador loopback; objetivo final desktop Windows com instalador único EXE/MSI, atualização, rollback e ícone coerente. Index de raiz deve ser vitrine de download, não UI interna.

## 16 bancadas — critérios de conclusão
| Bancada | Critério |
|---|---|
| Manipulação de objetos | Pegar, transportar, soltar e estabilizar sob contato realista |
| Mãos e dedos | Preensão multiponto, pressão, deslizamento, força, motricidade fina |
| Coordenação corporal | Cinemática/dinâmica de vários corpos e coordenação bilateral |
| Equilíbrio | Centro de massa, suporte e recuperação |
| Ferramentas | Uso de instrumentos e sequências de tarefas |
| Mimetismo motor | Importar demonstrações, sincronizar e aprender política |
| Materiais | Papel, tecidos, cordas, objetos frágeis e deformáveis |
| Obstáculos | Prevenir colisões do braço, carga e ambiente ao longo do caminho |
| Evolução motora | Comparar estratégias e registrar ganhos/falhas |
| Transferência | Adaptar habilidades e validar generalização |
| Robótica | Simulação, limites, parada de emergência e homologação específica |
| Reflexos e recuperação | Perturbação, replanejamento e parada segura |
| Experimentos paralelos | Isolamento, sementes, orçamento de recursos, resultados independentes |
| Biblioteca de habilidades | Versionar episódios, condições, métricas, políticas e proveniência |
| Diagnóstico motor | Telemetria, inspeção de erro e reprodução |
| Modo aula | Demonstração guiada, explicações e exercícios |

## Arquitetura
```mermaid
flowchart TD
 A[Objetivo + cena + corpo] --> B[Percepção e pose]
 B --> C[Hipóteses de preensão]
 M[Memória versionada] --> C
 C --> D[Planejamento e refinamento temporal]
 D --> E[Simulação física e contato]
 E --> F{Validação de limites}
 F -- Reprovado --> G[Diagnóstico e alternativa]
 G --> D
 F -- Aprovado --> H[Execução em simulador]
 H --> I[Avaliação de resultado]
 I --> J[Aprendizado e comparação]
 J --> M
 J --> K[Relatório e evidências]
```
Core (orquestração), Motion (trajetórias), Task (decomposição), Grasp/Hands/Touch/Force (preensão e sensores), Body/Balance (coordenação), Vision (percepção), Sim/Dynamics/Materials (física), Mimic/Learning (imitação e reforço), Memory/Predict/Adapt/Evolution/Transfer (conhecimento e evolução), Reflex/Recovery/Safety (limites), Diagnostics/Lab/Academy/Bridge (experimentos, ensino e integração).
Um aplicativo, vários adaptadores isolados: manifesto de capacidades, versão, licença, plataforma, timeout/cancelamento e dependências; contratos em SI, frames e coordenadas; scene, robot, goal, trajectory, contact, episode, metrics, policy e provenance. ROS/CUDA/PyTorch/simuladores em workers separados quando necessário. Falha de adaptador deve ser visível. SQLite e JSON locais, migrações com backup, fontes/datasets versionados e hashes; não publicar dados pessoais ou credenciais.

## Pesquisa: 46 candidatos GitHub (não integrados; licenças/versões a auditar)
**Planejamento e controle (14):** [Webots](https://github.com/cyberbotics/webots), [RViz](https://github.com/ros2/rviz), [MoveIt 2](https://github.com/moveit/moveit2), [MoveIt Task Constructor](https://github.com/moveit/moveit_task_constructor), [cuRobo](https://github.com/NVlabs/curobo), [OMPL](https://github.com/ompl/ompl), [Ruckig](https://github.com/pantor/ruckig), [Pinocchio](https://github.com/stack-of-tasks/pinocchio), [Drake](https://github.com/RobotLocomotion/drake), [Robotics Toolbox](https://github.com/petercorke/robotics-toolbox-python), [ros2_control](https://github.com/ros-controls/ros2_control), [ros2_controllers](https://github.com/ros-controls/ros2_controllers), [FCL](https://github.com/flexible-collision-library/fcl), [BehaviorTree.CPP](https://github.com/BehaviorTree/BehaviorTree.CPP).
**Simulação (12):** [MuJoCo](https://github.com/google-deepmind/mujoco), [Menagerie](https://github.com/google-deepmind/mujoco_menagerie), [robosuite](https://github.com/ARISE-Initiative/robosuite), [ManiSkill](https://github.com/mani-skill/ManiSkill), [SAPIEN](https://github.com/haosulab/SAPIEN), [Gazebo](https://github.com/gazebosim/gz-sim), [Bullet](https://github.com/bulletphysics/bullet3), [Habitat-Sim](https://github.com/facebookresearch/habitat-sim), [Isaac Lab](https://github.com/isaac-sim/IsaacLab), [SOFA](https://github.com/sofa-framework/sofa), [Chrono](https://github.com/projectchrono/chrono), [SoftGym](https://github.com/Xingyu-Lin/softgym).
**Aprendizado (9):** [LeRobot](https://github.com/huggingface/lerobot), [robomimic](https://github.com/ARISE-Initiative/robomimic), [Diffusion Policy](https://github.com/real-stanford/diffusion_policy), [ACT](https://github.com/tonyzhaozh/act), [RLBench](https://github.com/stepjam/RLBench), [Gymnasium](https://github.com/Farama-Foundation/Gymnasium), [Gymnasium Robotics](https://github.com/Farama-Foundation/Gymnasium-Robotics), [Stable-Baselines3](https://github.com/DLR-RM/stable-baselines3), [DROID Policy Learning](https://github.com/droid-dataset/droid_policy_learning).
**Visão e diagnóstico (11):** [Dex-Net](https://github.com/BerkeleyAutomation/dex-net), [GraspNet](https://github.com/graspnet/graspnet-baseline), [Contact-GraspNet](https://github.com/NVlabs/contact_graspnet), [FoundationPose](https://github.com/NVlabs/FoundationPose), [OpenCV](https://github.com/opencv/opencv), [Open3D](https://github.com/isl-org/Open3D), [MediaPipe](https://github.com/google-ai-edge/mediapipe), [TACTO](https://github.com/facebookresearch/tacto), [Rerun](https://github.com/rerun-io/rerun), [URDFPy](https://github.com/mmatl/urdfpy), [Hypothesis](https://github.com/HypothesisWorks/hypothesis).

## Fontes externas (20)
[Webots](https://cyberbotics.com/), [MoveIt](https://moveit.ai/), [OMPL](https://ompl.kavrakilab.org/), [Ruckig](https://ruckig.com/), [MuJoCo](https://mujoco.readthedocs.io/), [SAPIEN](https://sapien.ucsd.edu/), [ManiSkill](https://maniskill.readthedocs.io/), [Drake](https://drake.mit.edu/), [Peter Corke](https://petercorke.com/toolboxes/), [Gazebo](https://gazebosim.org/), [SOFA](https://www.sofa-framework.org/), [CoppeliaSim](https://coppeliarobotics.com/), [licenciamento CoppeliaSim](https://manual.coppeliarobotics.com/licensing.html), [LeRobot](https://huggingface.co/docs/lerobot/en/index), [robomimic](https://robomimic.github.io/), [MIT Robotic Manipulation](https://manipulation.mit.edu/), [DROID](https://droid-dataset.github.io/), [Open X-Embodiment](https://robotics-transformer-x.github.io/), [GraspNet](https://graspnet.net/), [Isaac Lab](https://docs.nvidia.com/isaaclab/).
Escolha: Webots/RViz referência visual, MuJoCo primeiro simulador externo, MoveIt/OMPL/Ruckig planejamento, cuRobo opcional GPU, LeRobot/ACT/robomimic demonstração, ManiSkill/Gymnasium aprendizagem, SOFA flexíveis, Rerun telemetria. Habitat-Sim e Isaac Lab opcionais por manutenção/recursos. Conferir licenças de código, modelos, datasets, pesos e assets separadamente; preservar avisos; licença própria pendente.

## Integração com ecossistema (planejada)
OTA/OCROTA/VOTRA/ÍRIS percepção; MRC padrões; MNEMOS memória; ONÍRIA previsão; GÊNESIS estratégias; CINÉTICA/MATERIA física; MORFOGÊNESE/MERE corpos; ÂNIMA animação; CERBERUS/ARGOS validação; CAIN Autotelic experimentação; XODÓ desenvolvimento corporal; ROBOFICINA robótica; PLAYER/Studio Games personagens; ORIGAMI flexíveis; BIM comportamentos; RIP Studio automação; Arquiteto Infinity coordenação. Nenhuma integração externa operacional comprovada. PRÁXIS produz habilidades, trajetórias e evidências reutilizáveis; só exporta experiências autorizadas e sanitizadas.

## Plano de desenvolvimento e homologação
1. Preservar núcleo, baseline e regressões (V0.4 candidata).
2. Contatos físicos 3D com MuJoCo/Menagerie, torque e dedos; comparar com modelo experimental.
3. MoveIt/OMPL/Ruckig: trajetórias, colisões contínuas, recuperação e execução simulada; cuRobo opcional.
4. Demonstrações LeRobot/ACT/robomimic, dados versionados e teste de generalização separado.
5. ManiSkill/Gymnasium: tentativa e erro com sementes, baselines, métricas e aprendizado verificável.
6. Memória adaptativa, transferência, flexíveis, paralelismo, percepção e ecossistema.
7. Completar 16 bancadas, acessibilidade, modo aula, logs e testes UI.
8. [Protocolo Universal](PROTOCOLO.md) e [PTSA](PTSA_PROTOCOLO_V1.0.md): baseline por commit, evidências antes/depois, regressão, falhas esperadas vs defeitos, estresse e revisão independente.
9. Build Windows x64 e instalador único: instalação limpa/atualização/rollback, preservar dados, ícone, portal index, release com hashes e capturas reais. Não declarar homologado sem teste em Windows.
10. Publicar em repositório próprio quando criação estiver disponível; manter cópias e histórico. Não substituir documentação central existente.

## Execução local
Extrair pacote, Python 3.11+, executar ABRIR_PRAXIS.bat ou `python run.py`; navegador local em http://127.0.0.1:8765/. Laboratório físico 3D: simular, validar contato, reproduzir e exportar. `python -m unittest discover -s tests -p "test*.py" -v`. MuJoCo opcional ainda não homologado. Não há instalador Windows nem hardware conectado. Os testes comprovam apenas os casos testados no motor experimental, não desempenho físico real ou aprendizado neural.


## Rodada V0.5.0 — planejamento, demonstração e memória espacial

**17/12/2026 — candidato local, não homologado.** Baseline V0.4: 37 testes unitários reexecutados e aprovados. Preservado pacote anterior. Núcleo experimental agora compara rota direta e até seis desvios laterais mantendo altura, força, massa e atrito especificados. Pré-valida posição inicial; verifica a carga entre amostras por segmento; os elos ainda são verificados discretamente a 240 Hz. Seleciona apenas trajetórias bem-sucedidas pela heurística de comprimento, duração simulada e erro final. Busca limitada: não provar inexistência de rota nem colisões contínuas de elos.

**Memória e demonstração:** SQLite registra melhor rota por impressão digital de cena e parâmetros; reaproveitamento sempre revalidado pelo simulador. Importa JSON de até oito pontos XYZ (metros), recusa demonstrações inválidas ou malsucedidas sem substituir habilidade aceita, exporta rota e episódio. Interface do laboratório 3D recebeu comparação, aprendizado/salvamento, revalidação, importação e exportação de rotas. Isso constitui busca por tentativa e erro e memória de rotas, não treinamento neural/LeRobot/RL. As 16 bancadas e identidade visual anteriores foram mantidas; nem todas funcionais.

**Evidências locais:** 51/51 unitários (37 regressão, 14 novos); 24 cenas sintéticas comparadas, 168 candidatos avaliados, rota direta 12/24, busca 24/24, 12 recuperações, 0 regressões no conjunto. 9 verificações de Handler real em memória e 5 de interface Chromium com ponte offline para o Handler, zero exceções JS observadas. Navegação HTTP local direta bloqueada no ambiente, portanto não homologada. Sintaxe JS aprovada. Captura real da interface por essa ponte, não imagem conceitual. Tentativa de instalar MuJoCo falhou por ausência de distribuição acessível.

**Entrega:** pacote local PRAXIS_0.5.0_LOCAL.zip, SHA-256 `026c1039c4d2a1921fb2d5e870c47ee4a68a6893db315ddb37a9ef888dc6d0fd`, 82 arquivos. Inclui relatório docs/RODADA_V05.md, evidências, código, testes, manifesto de hashes e index de apresentação desktop na raiz. O pacote não foi enviado ao GitHub. Busca pelo repositório independente continuou sem resultados; conector não oferece criação de repositório. Não há release ou instalador Windows.

**Pendências:** simulador profissional de contatos/torque, MoveIt 2, cuRobo, LeRobot, ManiSkill e demais integrações, imitação por vídeo/sensores, generalização e transferência entre corpos, materiais flexíveis, experimentos efetivamente paralelos, completar bancadas, teste independente, homologação Windows e distribuição. Não conectar hardware real. PTSA aplicado nesta rodada aos testes e regressão; homologação integral pendente.


## Rodada 1/5 — V0.6.0

17/12/2026. Fontes de execução, 65 testes unitários e benchmark publicados na [pasta dedicada](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/tree/dev/praxis-v06-source/projetos/PRAXIS/V0.6), commit 9edb12ecf7229c0bca9da2b0cad016dfb2acfa9a, [PR #17](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/pull/17) aberto em rascunho, não mesclado. Repositório independente não localizado; instruções de criação incluídas. ZIP integral local PRAXIS_0.6.0_LOCAL.zip, SHA-256 f4ad13c632c17f53fd5ef73dc0a9f228aedd7ea604ea0d9c93e2ad0e6965b97f. V0.4/V0.5 preservados por hash.
- Baseline 51/51, regressão final 65/65 (14 novos); 24/24 cenas de estresse e 168 candidatos. Cinco verificações HTTP; Chromium via ponte para backend real. Sem homologação visual independente ou Windows.
- Mão radial de cinco dedos, 15 juntas, inércia diagonal, torque PD e contato normal com esfera fixa. Pinch 2 contatos, epsilon 0, limite vertical 1,963 N; power 5 contatos, epsilon 0,202395, limite 4,908 N. Exigência 2,943 N; pressão de pico 33,674 kPa. Fechamento idealizado de wrench 6D, não dinâmica completa nem levantamento real.
- Multiprocessing spawn, 24 cenas, quatro processos, 9,482794 s serial e 4,205038 s paralelo, 2,2551x; resultados iguais. Lote de 4 cenas 0,37x. Medição Linux, sem garantia de speedup em outros ambientes.
- Warm start de cena exata, revalidado e fallback frio. A/B 32 cenas: 30/32 ambos, 68 vs 48 avaliações, 2,493368 vs 2,202790 s; 24 hits. Nas repetidas 24/24 ambos e 15,55% menor tempo; inéditas 6/8 ambos, sem hits. Pré-treinamento separado 8,502964 s. Sem generalização ou aprendizado neural.
- Adaptadores MuJoCo 3.3.5 (MJCF, contato e teste de queda) e LeRobot 0.7.1 (conversor XYZ de dataset local) documentados para Python 3.12 Windows. Dependências indisponíveis neste ambiente; somente XML e conversão sintética testados. Sem homologação dos motores.
- Próxima prioridade: objeto livre, contato tangencial e dinâmica acoplada no solver; validar adaptadores e generalização em conjunto separado. MoveIt 2/cuRobo, Windows MSI/EXE e conclusão das bancadas pendentes.

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 69

1. Empacotar como plugin do Ateliê de Motores (contrato de entrada/saída, parâmetros, testes). Por quê: pedido direto: um programa de motores, não uma tela por motor
2. Publicar no GitHub o código que hoje está só no PC/DOCUMENTA-O-BASE. Por quê: o repositório está vazio
3. Publicar o código local (V0.4/V0.5) no repositório. Por quê: README/ficha dizem que existe localmente
4. Definir interface e primeira tela. Por quê: sem tela
5. Integração com MNEMOS e o grafo do Nerael. Por quê: são motores do ecossistema

### Da análise da estrutura do código

1. **Média.** Testar primeiro com a ROBOFICINA. Por quê: É o programa que usaria manipulação de verdade.
