# DÉDALO — Motor de Engenharia Robótica Evolutiva

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV66%20-%20MERE%20-%20D%C3%89DALO/INV66-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20MERE%20-%20D%C3%89DALO.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV66 - MERE - DÉDALO](imagens-dos-programas/INV66%20-%20MERE%20-%20D%C3%89DALO/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (D geométrico com hexágono e articulações) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.


**Idealizador:** Douglas Corrêa Cavasso. **Registro:** 17/12/2026. **Versão local:** 0.6.0 experimental (ver Rodada 1/5 ao final). **Prioridade:** altíssima.
**Modalidade:** aplicativo desktop local, inicialmente Windows x64 como alvo; testes atuais em Linux/Xvfb. Python 3.10+ com Tcl/Tk. Entrada operacional atual: `python -m dedalo` ou `ABRIR_DEDALO.bat`. Não há instalador ou release homologado. MERE é o nome anterior, substituído por DÉDALO, sem projeto duplicado.
**Repositório próprio previsto:** `douglascorreacavasso/DEDALO-Engenharia-Robotica-Evolutiva`. Consulta exata retornou 404 e busca por nome não encontrou repositório acessível. O conector atual não oferece criação de repositório; código local não publicado. Não confundir este registro documental com publicação do programa.

## Missão e fronteiras
Laboratório de geração, coevolução e otimização experimental de corpos, articulações, distribuição de massa, atuadores, locomoção e arquiteturas mecânicas. A ROBOFICINA permanece como oficina de construção e ensaio real. DÉDALO produz hipóteses e candidatos rastreáveis; não certifica estruturas nem aciona hardware automaticamente. Beneficiários prioritários: ROBOFICINA, XODÓ, Mesa3D e CAIN.
Objetivos: reduzir massa, trabalho mecânico, consumo (quando medido) e custo, aumentar estabilidade, deslocamento, carga útil e robustez. Manter soluções distintas, não apenas um vencedor. Distinguir simulação planar, dinâmica 3D, ensaio real e aprovação de engenharia.

## Identidade e interface
Forja Evolutiva; slogan "A engenharia que evolui". Ícone próprio D geométrico com hexágono e articulações, em SVG/PNG/ICO no pacote local. Paleta: fundo #101820, painel #182630, componente #20333E, bronze #E9B675, ciano #58D9D7, verde #9CDAAA, alerta #E3A28E, texto #EDF5F4. Organização inspirada em Webots, Choreonoid e URDF-Studio (árvore, visualização, propriedades, experimentos); implementação Tkinter própria, sem código desses projetos incorporado. Preservar marca e funcionalidades a cada revisão.
Abas atuais: Laboratório, Estrutura, Simulação planar, Evolução, Diversidade, Genealogia, Integrações, Exportação, Montagem 4R/6R, Física 3D opcional, Topologia modular. A última inclui árvore de componentes rígidos, adição por pai, remoção de folhas, juntas fixas/revolutas/contínuas/prismáticas, massa e centro de massa, detecção de sobreposição de caixas na pose neutra, vista frontal e exportação JSON/URDF. Não é CAD arbitrário nem verificação de colisões em movimento.

## Levantamento tecnológico e estratégia de mesclagem
Candidatos de repositórios: [Webots](https://github.com/cyberbotics/webots), [Choreonoid](https://github.com/choreonoid/choreonoid), [URDF-Studio](https://github.com/OpenLegged/URDF-Studio), [Robot Designer](https://github.com/cyberbotics/robot-designer), [Phobos](https://github.com/dfki-ric/phobos), [Blender Robot Designer](https://github.com/HBPNeurorobotics/BlenderRobotDesigner), [Modular HHCM](https://github.com/ADVRHumanoids/modular_hhcm), [Revolve2](https://github.com/ci-group/revolve2), [Evolution Gym](https://github.com/EvolutionGym/evogym), [EvoGym datasets](https://github.com/EvolutionGym/evogym-datasets), [ModularEvoGym](https://github.com/Yuxing-Wang-THU/ModularEvoGym), [RoboGrammar](https://github.com/allanzhao/RoboGrammar), [MuJoCo](https://github.com/google-deepmind/mujoco), [Menagerie](https://github.com/google-deepmind/mujoco_menagerie), [dm_control](https://github.com/google-deepmind/dm_control), [pyribs](https://github.com/icaros-usc/pyribs), [pymoo](https://github.com/anyoptimization/pymoo), [Stable Baselines3](https://github.com/DLR-RM/stable-baselines3), [CadQuery](https://github.com/cadquery/cadquery), [FreeCAD](https://github.com/FreeCAD/FreeCAD), [SoftRobots](https://github.com/SofaDefrost/SoftRobots), [Gazebo ROS2 Control](https://github.com/ros-controls/gz_ros2_control), [ROS2 Controllers](https://github.com/ros-controls/ros2_controllers).
Fontes e programas externos: [Project Chrono](https://projectchrono.org/) (veículos, esteiras e terreno), [SOFA](https://www.sofa-framework.org/) (deformáveis), [Drake](https://drake.mit.edu/) (controle e verificação), [Cyberbotics](https://cyberbotics.com/), [Choreonoid](https://choreonoid.org/), [FreeCAD](https://www.freecad.org/), [OpenSCAD](https://openscad.org/), [Code_Aster](https://code-aster.org/en), [SALOME](https://www.salome-platform.org/), [RoboMorph](https://robomorph.github.io/), [NIST](https://www.nist.gov/el/intelligent-systems-division-73500/standard-test-methods-response-robots), [CoppeliaSim](https://coppeliarobotics.com/), [ROBOTIS](https://emanual.robotis.com/). Complementos de aceleração: [Isaac Lab](https://developer.nvidia.com/isaac/lab), [MuJoCo MJX/Warp](https://mujoco.readthedocs.io/).
Lista candidata do levantamento anterior, não auditoria de licenças nem confirmação de compatibilidade. Verificar identidade, licença, commit/versão, dependências e licença individual de modelos antes de distribuir. CoppeliaSim apenas referência enquanto sua licença não autorizar outro uso.
Cruzamentos: Revolve2 + RoboGrammar (gramáticas e corpos modulares); EvoGym + SOFA (busca voxel 2D e validação deformável); MuJoCo + Menagerie (dinâmica e modelos de referência); Chrono + MuJoCo (mobilidade terrestre); Drake como comparador independente; pyribs + pymoo (diversidade e Pareto); CadQuery/FreeCAD/OpenSCAD (engenharia paramétrica); Code_Aster/SALOME (FEM); Webots/Gazebo/ROS2 (sensores e controle); Stable Baselines3 + PRÁXIS (controle motor); NIST + CERBERUS (metodologia e regressão). Priorizar MuJoCo CPU, bibliotecas opcionais isoladas e só depois GPU; medir desempenho e memória. Nenhum desses motores está homologado nesta versão; adaptador MuJoCo escrito, instalação indisponível.

## Arquitetura e contratos
```mermaid
flowchart TD
 A[Objetivo e restrições] --> B[Memória de experiências]
 B --> C[Genoma e geração de topologias]
 C --> D{Validação geométrica}
 D -- inválido --> F[Registro de falhas]
 D -- válido --> E[Simulação e treinamento de controle]
 E --> G[Avaliação multiobjetivo e diversidade]
 G --> H[Seleção, mutação e cruzamento]
 H --> C
 G --> I[Validação independente em cenários inéditos]
 I --> J[Exportação CAD e revisão humana]
 I --> B
 F --> B
```
Arquitetura alvo: UI desktop -> orquestrador com fila, orçamento, cancelamento, seeds e checkpoints -> genoma canônico -> adaptadores isolados -> métricas e validação -> memória e exportação. Núcleo atual Python e Tkinter; sem fila multiprocesso ou API de integração homologada. Unidades SI e sistema de coordenadas de mão direita, Z para cima. Contratos alvo RobotGenome, ExperimentSpec, TrialResult, ArtifactManifest: identificador/hash, esquema, origem, licença, links, juntas, sensores, atuadores, controlador, backend e versão, seed, cenário, duração, passo, métricas e logs. Persistência futura SQLite + artefatos SHA-256; manter importação validada e sem execução automática.
Contratos existentes: `dedalo.experiment/0.1` (genoma planar de sete parâmetros); `dedalo.assembly/1` (4R/6R); `dedalo.topology/1` (árvore rígida até 128 links, dimensões e massa, offsets e eixos unitários). Exportação URDF e MJCF para montagem; topologia JSON/URDF apenas. Não converter modelos incompatíveis silenciosamente.

## Motores e bancadas alvo
25 motores: requisitos; genética; morfologia; geometria; massa/inércia; articulações; atuadores; sensores; física rígida; física flexível; ambientes; locomoção; manipulação; controle; coevolução; evolução; diversidade; otimização; energia; materiais; fabricação; validação; memória; transferência; educação.
30 bancadas planejadas, agrupadas nas abas: laboratório, criação, evolução automática, genética, esqueletos, articulações, mãos/dedos, pernas, rodas/esteiras, modular, flexível, biomimética, aérea, aquática, engenharia mecânica, materiais, energia, sensores, controle neural, terrenos, resistência, equilíbrio, evolução paralela, genealogia, museu, mimetismo, engenharia reversa, fabricação, robótica real supervisionada, modo aula. Não apresentar as 30 como implementadas.
Bancos alvo: corpos, peças, genomas, movimentos, controle, materiais, terrenos, falhas, soluções, genealogia, experiências e fabricação. Níveis N1 a N10: estrutura rígida, movimento simples, juntas, coordenação, locomoção, equilíbrio, adaptação, manipulação, coevolução, engenharia autônoma validada.

## Histórico e estado comprovado
- 0.1.0: núcleo evolutivo planar, identidade e interface inicial. 24 candidatos × 12 gerações = 288 avaliações, 277 genomas distintos, 22 nichos e 26 soluções não dominadas registrados. Índice heurístico, não medida industrial.
- 0.2.0: oito abas e mimetismo de organização visual.
- 0.3.0: dez abas, montagem 4R/6R e lastro, centro de massa, margem estática idealizada, exportação JSON/URDF/MJCF; 17 testes passaram e 1 foi omitido por falta de MuJoCo.
- 0.4.0: preserva as anteriores e adiciona a 11ª aba de topologia. Teste atual: 23 identificados, 22 aprovados, 1 omitido (MuJoCo ausente); navegação 11/11; adição/remoção via GUI testada; evolução planar de 288 avaliações repetida em smoke test. Capturas reais geradas no ambiente Linux/Xvfb. Modelo de referência: 3 links, 2 juntas móveis, 4,30 kg, nenhuma sobreposição de caixas na pose neutra. Não é validação de dinâmica.
Limitações: motor planar aproximado apenas para genoma 4R; montagem e topologia independentes do ciclo evolutivo; topologia com caixas alinhadas e pivôs no centro dos links, sem cinemática dinâmica, colisões em movimento, edição direta de todos os parâmetros de junta ou homologação ROS; MuJoCo indisponível (pip sem distribuição compatível no ambiente). Nenhuma integração operacional com terceiros ou hardware. Windows, instalador, atualização automática, release, auditoria integral PTSA e revisão independente pendentes.

## Integração com ecossistema
ROBOFICINA: candidatos + resultados físicos supervisionados; XODÓ: corpos e controladores; Mesa3D/HEFESTO: peças, dimensões, tolerâncias; CAIN/GÊNESIS: propostas criativas; CINÉTICA/MATERIA: dinâmica e propriedades; MORFOGÊNESE: formas; PRÁXIS/ÂNIMA: aprendizado motor; MNEMOS/MRC/HIP: experiências, padrões e hipóteses; ONÍRIA: previsões; HEUREKA: experimentos; CERBERUS/ARGOS: testes e falhas; OTA/OCROTA/VOTRA/SCAN3D: percepção e reconstrução; PLAYER/Studio Games: corpos virtuais; Arquiteto Infinity: orquestração. Integrações planejadas, contratos antes de implementação.

## Plano de desenvolvimento e homologação
1. Preservar baseline local e publicar fonte, documentação e evidências no repositório próprio quando disponível. 2. Homologar MuJoCo real em 4R/6R, comparar sementes e passos de integração, incorporar modelos Menagerie com revisão de licença. 3. Expandir editor de topologia para pivôs independentes, formas, cinemática, colisões em movimento e MJCF; ligar genoma à topologia. 4. Revolve2 e Evolution Gym isolados, coevolução de corpo e controlador. 5. RoboGrammar, pyribs/pymoo; diversificar arquiteturas. 6. Chrono/SOFA/Drake e ensaios independentes. 7. Engenharia paramétrica, integração, memória, modo aula e paralelismo. 8. Homologação Windows x64, instalador único com atualização, reparo, rollback, tutorial na primeira execução, logs, releases, index de apresentação para desktop, testes de instalação limpa.
Aplicar [Protocolo Universal](PROTOCOLO.md) e [PTSA](PTSA_PROTOCOLO_V1.0.md) com baseline, regressão, testes reproduzíveis, logs, evidências reais, branch/PR para mudanças e revisão independente. Não contabilizar testes como ciclos PTSA. Sem homologação integral nesta etapa.


## Rodada 05 — v0.5.0 (17/12/2026)
Evolução incremental da v0.4.0, preservada em pacote separado. Nova 12ª aba Cinemática: juntas revolutas, contínuas e prismáticas, pivôs independentes, limites, cinemática direta hierárquica, vista axonométrica, CG na pose atual e interferências de caixas orientadas (SAT). Varredura de 41 amostras de zero até a pose atual, executada em thread com descarte de resultados obsoletos. Não é colisão contínua nem dinâmica; sem forças, gravidade ou controle físico. Campo opcional pivot em dedalo.topology/1: novo leitor aceita versões anteriores; leitor antigo não aceita novo campo. URDF e MJCF de topologia de base fixa, sem atuadores, com origens consistentes; teste estrutural, não homologado em ROS/MuJoCo. Exemplo real: braço de 0 a 0,6 rad, 40/41 poses com penetração base/braço, primeira fração 0,025; alternativa geométrica com altura do braço +0,04 m e pivôs nas extremidades inferiores, 0/41 no mesmo ensaio. A folga não comprova conexão mecânica ou fabricação. Testes locais: 31 identificados, 29 aprovados, 2 omitidos por ausência do MuJoCo; 12 abas navegadas, regressão planar de 288 avaliações, 300 pares de caixas aleatórios avaliados quanto à simetria do SAT. Capturas reais Linux/Xvfb e JSON comparativo no pacote local. Nova tentativa de instalação de MuJoCo sem distribuição disponível no índice do ambiente. Consulta exata do repositório próprio novamente retornou 404; conector sem operação de criação, código não publicado. Próximos alvos: MuJoCo/Menagerie, cinemática inversa e integração de topologia ao genoma, Revolve2, Evolution Gym, validação cruzada e instalador Windows. Não homologado integralmente segundo PTSA.


## Rodada 1/5 — v0.6.0 (17/12/2026)
Base v0.5.0 preservada. Nova aba 13 Avançado com biblioteca paramétrica (braço, perna, mão, garra), IK posicional Jacobiano/DLS com limites, CCD conservadora de segmentos/cápsulas e coevolução de escalas morfológicas e setpoints. IK: 30/30 alvos gerados por FK, erro máximo 9,366 µm, média 3,267 µm, 4–9 iterações; sem orientação, garantia global ou restrição de colisão. CCD: dois ensaios de tunneling com 0/41 amostras discretas e contato detectado; testemunhas nas frações 0,5055007935 e 0,4992599487 (53 e 39 avaliações). `possible` não prova ausência de contato. Cápsulas envolventes, um par por vez na UI, não certifica CAD. Coevolução: 32×50=1.600 candidatos em 3 alvos, fitness -0,2519014240 → -0,1199565090 (redução de custo 52,38%), erros finais 0,0772064/0,0186022/0,0347343 m. Topologia de parentesco fixa; escalas e setpoints em malha aberta, não dinâmica nem controlador neural. Gráfico e aplicação de candidato na GUI (720 avaliações em ensaio separado). 44 testes, 41 aprovados e 3 omitidos por MuJoCo ausente, zero falhas, 13 abas navegadas. Novo adaptador compara centros de geometria em pose não neutra; ainda não executado com MuJoCo. Windows CPython 3.12 x64: `py -3.12 -m pip install "mujoco==3.3.7"` (preferir venv; wheel confirmado no PyPI, compatibilidade do DÉDALO não homologada).

Contingência: consulta do repo próprio novamente 404. [Código incremental, modelos e documentação em pasta isolada](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/tree/dev/dedalo-v060/projetos-em-preparacao/DEDALO/v0.6.0), commit `12e7625cf3e0083b34147dde2ba5056e369bc9bc`, [PR #15 em rascunho](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/pull/15), não mesclado. ZIP de delta SHA-256 `148beb1f3fe47a865ad416bb6be7ec810e24bdb3c99a390cd812147296cff94a` e 14 arquivos alterados, não cópia integral da base. Pacote integral separado na conversa. Próxima prioridade: mutação do parentesco/número de links, coevolução multi-alvo e CCD na aptidão, memória/checkpoints, integração Revolve2/Evolution Gym e homologação MuJoCo/Menagerie. Física 3D, integração externa, Windows, instalador, auditoria PTSA e revisão independente permanecem pendentes.

Ajuste final de interface da v0.6.0: commit de contingência `c96a80e17a5971fa8f028b2101e7c37d3e939b92`, preservando botão de aplicação dos parâmetros em 1360×850, com as 13 abas em uma linha. Testes repetidos com 41 aprovados/3 omitidos; smoke GUI aprovado. O ZIP de delta no GitHub é da candidata anterior ao ajuste; a pasta `delta/` contém o código corrigido e o README orienta substituir `dedalo/ui.py`. Pacote local integral final v0.6.0: SHA-256 `c3448c6a6966ec3683cb8a952d9b84c20e74f3ef68e53be918af53aef7e0ad71`; 91 arquivos verificados no manifesto interno.

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 66

1. Empacotar como plugin do Ateliê de Motores (contrato de entrada/saída, parâmetros, testes). Por quê: pedido direto: um programa de motores, não uma tela por motor
2. Publicar no GitHub o código que hoje está só no PC/DOCUMENTA-O-BASE. Por quê: o repositório está vazio
3. Publicar o código local (V0.4/V0.5) no repositório. Por quê: README/ficha dizem que existe localmente
4. Definir interface e primeira tela. Por quê: sem tela
5. Integração com MNEMOS e o grafo do Nerael. Por quê: são motores do ecossistema

### Da análise da estrutura do código

1. **Média.** Escolher um nome só: MERE ou DÉDALO. Por quê: O mesmo motor aparece com os dois nomes.
