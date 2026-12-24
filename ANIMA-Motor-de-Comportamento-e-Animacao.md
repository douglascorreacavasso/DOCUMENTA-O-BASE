# ÂNIMA Studio — Motor de Comportamento e Animação

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV80%20-%20%C3%82NIMA/INV80-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20%C3%82NIMA.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV80 - ÂNIMA](imagens-dos-programas/INV80%20-%20%C3%82NIMA/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (figura articulada, núcleo de energia e órbitas violeta/ciano) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.

**Idealização e direção:** Douglas Corrêa Cavasso  
**Revisão:** 17/12/2026 — 0.4.0 experimental local. **Prioridade:** altíssima.  
**Repositório de produto pretendido:** ANIMA-Comportamento-e-Animacao. Consultado na conta do autor: não localizado (404). Criação não disponível no conector desta sessão; não há publicação do produto confirmada. Esta ficha pública registra o desenvolvimento, não um release.
**Modalidade:** aplicativo desktop Windows x64 prioritário, motor compartilhado e SDK; prévia HTML local de desenvolvimento, não instalador. CPU local; GPU opcional. Outros sistemas e requisitos mínimos ainda não homologados.

## 1. Objetivo e escopo
Conectar corpo, movimento, percepção, objetivo, decisão, interação e aprendizado. Suportar humanoides, quadrúpedes, robôs, criaturas assimétricas, rodas, esteiras e estruturas articuladas arbitrárias. Beneficiários: PLAYER, Studio Games, XODÓ, CAIN/CAIN Studio e ROBOFICINA. O sistema deverá permitir autoria manual, execução autônoma supervisionada e exportação de recursos reutilizáveis, sem confundir animação visual com dinâmica física validada.

## 2. Identidade e organização visual
Ícone original: figura articulada, núcleo de energia e órbitas violeta/ciano. PNG, SVG e ICO no pacote local. Paleta: fundo #0B1020, painéis #151C30, bordas #29344C, violeta #B09AFF, ciano #65E2ED, verde #73E0B1, alerta #E7BD78, texto #E8EDFA. Mimetismo funcional da organização do Blender/Godot e referência de pose do Cascadeur, sem copiar ativos proprietários. Barra de bancadas, viewport, inspetor, timeline, importação múltipla e exportação. Doze bancadas preservadas: Visão geral; Corpo & Rig; Animação; Captura & Mimetismo; Navegação; Comportamento; Física & IK; Aprendizado; Biblioteca; Integrações; Modo aula; Rig 3D & Keyframes. A V0.4 acrescenta controles de malha à última. Capturas reais V0.1–0.4 e fluxograma vetorial no acervo local; não anexados a este commit textual.

## 3. Arquitetura e 25 motores
| Motor | Função | Tecnologia candidata |
|---|---|---|
| Core | Relógio, cena, estados e coordenação | Godot + C++ |
| Skeleton | Hierarquia de ossos, bind pose | Skeleton3D, Ozz |
| Rigging | Pesos e deformação | Ozz, glTF, Blender auxiliar |
| Anatomy | Restrições por morfologia | OpenSim como referência |
| Motion | Clips e movimento procedural | Ozz, motion matching |
| IK | Alvos e cadeias | FABRIK e solucionadores próprios |
| FK | Transformações hierárquicas | Ozz/Godot |
| Retarget | Correspondência entre esqueletos | Godot, Ozz |
| Blend | Transições, camadas, root motion | AnimationTree/Ozz |
| Navigation | Navmesh, planejamento | Recast/Detour |
| Balance | Contatos e estabilidade | Jolt/MuJoCo |
| Reflex | Respostas sensoriais | LimboAI |
| Behavior | Árvores e estados | LimboAI ou BehaviorTree.CPP |
| Goals | Necessidades, metas, prioridades | Motor próprio |
| Decision | Escolha de ações | Árvores/políticas |
| Interaction | Objetos, manipulação | Jolt, PRÁXIS |
| Crowd | Agentes coletivos | Detour Crowd; RVO2 como comparação |
| Learning | Imitação e reforço | Gymnasium, SB3, ML-Agents |
| Memory | Experiências, versões | MNEMOS, armazenamento local |
| Perception | Estado e observações | VOTRA, MediaPipe |
| Expression | Face e corpo | Rigging e clips |
| Capture | Landmarks e mocap | FreeMoCap, Pose2Sim |
| Evolution | Variação experimental | GÊNESIS, MORFOGÊNESE |
| Validation | Invariantes, testes, diagnóstico | CERBERUS, ARGOS |
| Bridge | SDK e formatos | JSON, glTF, ONNX |
Um coordenador por personagem; apenas um proprietário do estado físico e das transformações em cada modo. O renderizador não decide movimento. Adaptadores isolados, contratos versionados, sem dependência obrigatória do Unity no runtime. Godot nativo como alvo; protótipo JS/Canvas com rasterizador CPU e caminho WebGL opcional. Python auxiliar para treinamento e captura; C++ GDExtension para runtime portável. 
```mermaid
flowchart TD
 A[Importar corpo / padrões] --> B[Validar geometria e hierarquia]
 B --> C[Bind pose e pesos]
 C --> D[Pose, IK/FK, clips e blend]
 P[Percepção do ambiente] --> G[Objetivos e decisão]
 G --> N[Navegação e planejamento]
 N --> D
 D --> F[Simulação e contatos]
 F --> V{Validação}
 V -- Inválido --> G
 V -- Válido --> E[Executar e renderizar]
 E --> M[Memória e métricas]
 M --> L[Aprendizado supervisionado]
 L --> G
 E --> X[Exportar SDK / ativos]
```
Ciclo de aprendizado não substitui automaticamente políticas aprovadas: versão candidata, avaliação em sementes inéditas e rollback.

## 4. Matriz de tecnologias candidatas (32 repositórios)
| Repositório | Integração proposta |
|---|---|
| [Godot](https://github.com/godotengine/godot) | base 3D |
| [godot-cpp](https://github.com/godotengine/godot-cpp) | extensão nativa |
| [Ozz Animation](https://github.com/guillaumeblanc/ozz-animation) | amostragem, blending |
| [Recast Navigation](https://github.com/recastnavigation/recastnavigation) | navmesh, Detour/Crowd |
| [LimboAI](https://github.com/limbonaut/limboai) | comportamento |
| [BehaviorTree.CPP](https://github.com/BehaviorTree/BehaviorTree.CPP) | alternativa SDK |
| [Jolt](https://github.com/jrouwe/JoltPhysics) | colisões, ragdolls |
| [MuJoCo](https://github.com/google-deepmind/mujoco) | dinâmica multijuntas |
| [dm_control](https://github.com/google-deepmind/dm_control) | ambientes de controle |
| [RVO2](https://github.com/snape/RVO2) | desvio recíproco |
| [MediaPipe](https://github.com/google-ai-edge/mediapipe) | landmarks |
| [FreeMoCap](https://github.com/freemocap/freemocap) | captura calibrada |
| [Pose2Sim](https://github.com/perfanalytics/pose2sim) | triangulação |
| [ezc3d](https://github.com/pyomeca/ezc3d) | C3D |
| [Assimp](https://github.com/assimp/assimp) | importação |
| [glTF](https://github.com/KhronosGroup/glTF) | especificação |
| [glTF Validator](https://github.com/KhronosGroup/glTF-Validator) | validação |
| [MakeHuman](https://github.com/makehumancommunity/makehuman) | corpos de referência |
| [Blender](https://github.com/blender/blender) | autoria, referência |
| [Godot Motion Matching](https://github.com/GuilhermeGSousa/godot-motion-matching) | transições |
| [Motion Matching Playground](https://github.com/OrpanAp/Motion-Matching-Playground) | experimentação |
| [Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | contrato de ambiente |
| [Stable-Baselines3](https://github.com/DLR-RM/stable-baselines3) | PPO/SAC |
| [Unity ML-Agents](https://github.com/Unity-Technologies/ml-agents) | ambiente auxiliar |
| [ONNX Runtime](https://github.com/microsoft/onnxruntime) | inferência |
| [DeepMimic](https://github.com/xbpeng/DeepMimic) | pesquisa de imitação |
| [PhysicsVAE](https://github.com/facebookresearch/PhysicsVAE) | pesquisa controle |
| [ArtiSynth](https://github.com/artisynth/artisynth_core) | biomecânica |
| [Dear ImGui](https://github.com/ocornut/imgui) | diagnóstico alternativo |
| [raylib](https://github.com/raysan5/raylib) | comparação |
| [AnimStudio](https://github.com/Sheggyb/AnimStudio) | referência editor |
| [OpenBone](https://github.com/UXCentury/open-bone) | referência 2D |

Fontes externas: [Blender Projects](https://projects.blender.org/), [Godot AnimationTree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html), [retargeting Godot](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/retargeting_3d_skeletons.html), [Cascadeur](https://cascadeur.com/help/introduction), [OpenSim](https://opensimconfluence.atlassian.net/), [FABRIK](https://www.andreasaristidou.com/FABRIK.html), [CMU Mocap](https://mocap.cs.cmu.edu/), [AMASS](https://amass.is.tue.mpg.de/license.html), [MaskedMimic](https://research.nvidia.com/labs/par/projects/maskedmimic/), [FreeMoCap](https://docs.freemocap.org/), [Khronos glTF](https://www.khronos.org/gltf/), [UNC RVO2](https://gamma.cs.unc.edu/RVO2/). Candidatos herdados da pesquisa V0.2; não representam bibliotecas mescladas. Fixar commits e revisar licenças/transitivas, dados, pesos e ativos antes de incorporar. Blender GPL e AnimStudio AGPL exigem estratégia de compatibilidade; Cascadeur proprietário apenas referência; AMASS restrito, CMU não revender dados diretamente. Não distribuir pesos ou dados sem autorização. 

## 5. Integração com ecossistema
PLAYER/Studio Games: runtime de NPCs e clips; XODÓ/MORFOGÊNESE: morfologias não humanas; CAIN: experiência motora; ROBOFICINA/MERE: simulação robótica, nunca acionar hardware sem validação e autorização; CINÉTICA/MATERIA: física/material; PRÁXIS: habilidades; VOTRA/ÍRIS/OCROTA/MIMESIS: percepção e captura; GÊNESIS: alternativas; ONÍRIA: previsão; MNEMOS: memória; MRC: padrões; ARGOS/CERBERUS: diagnóstico e testes. Contratos ainda não integrados. Fixar unidades SI, convenção de eixos, identificadores estáveis, taxas de atualização e propriedade de estado antes do SDK.

## 6. Estado verificável e histórico
- V0.1: protótipo local com A*, IK planar, três corpos, importação JSON e exportação.
- V0.2: 11 bancadas, design próprio e matriz de mesclagem; protótipo independente das bibliotecas nativas.
- V0.3: 12ª bancada Rig 3D & Keyframes; FK, câmera orbital, geometria com profundidade e iluminação, timeline por osso, exportação/reimportação de clips. Projeto Godot 4.5 candidato não executado.
- V0.4: preservação do ZIP V0.3; skinning linear CPU, malhas procedurais tubulares por segmento com dois pesos interpolados, transformação da bind pose, importação/exportação de malha JSON e seleção de rig/malha/ambos. Não é pele anatômica contínua ou malha GLB importada. Raio ajustável; até quatro influências por vértice aceitas no JSON. Validação de índices, finitude, pesos normalizados e ossos conhecidos.
- Baseline reexecutada nesta sessão: 24/24 testes Node; V0.4: 30/30 (inclui 6 testes novos, 100 poses por corpo/300 poses totais); teste Chromium: 12 abas, mudança visual da malha ao editar rotação, keyframes, exportação e reimportação de malha, três corpos, retorno à bancada, zero exceções JS; backend CPU 3D. Primeira tentativa de teste UI falhou por valor de preenchimento do slider ('.15'), corrigido para '0.15' e reexecutado. Não equivale a homologação física ou Windows.
- Código, logs e capturas da V0.4 permanecem locais. Não foi possível verificar Godot, WebGL, GLB nativo, Ozz, Recast, LimboAI, física, treinamento ou instalador.

## 7. Formatos e operação
Prévia local autocontida ANIMA-previa.html no navegador desktop; código em src/, testes em tests/, documentação em docs/, projeto candidato native-godot/. Formatos ativos: anima.project/1, anima.clip/1, anima.skin/1 (vertices p[3], weights [[bone,peso],...], triangles [i,j,k]). Exportar antes de trocar corpo; edição em memória. GLB/glTF, BVH, C3D e URDF são alvos de interoperabilidade, não suporte homologado. Limitar importações, rejeitar entradas inválidas; não executar dados importados. Modo aula com atividades introdutórias. Dados de treino e captura locais por padrão.

## 8. Roteiro e portões
1. Validar Godot no Windows, importação GLB com skin, bind pose e animação; comparar FK e deformação com referência.
2. Malha unificada, pintura de pesos, normalização, limites anatômicos, retargeting e IK 3D.
3. Ozz e blend com paridade; Recast/Detour e navmesh 3D; comportamento e objetivos com trace.
4. Jolt/MuJoCo: colisões, contatos, estabilidade; impedir atravessamentos nos cenários aprovados.
5. Captura de vídeo autorizado, calibração e métricas; motion matching, imitação e reforço; ONNX com fallback CPU.
6. SDK e validação cruzada com consumidores; cenas humanoide, quadrúpede, rodas, esteiras e robôs.
7. PTSA: baseline, testes unitários/propriedades, comparação visual, regressão, logs, sementes, revisão e rollback. Metas: zero violações nos casos de referência, navegação >=99% nos cenários solucionáveis validados, aprendizado comparado à linha de base. Não confundir metas com resultados.
8. Distribuição Windows x64: index raiz como vitrine, instalador único EXE/MSI que instala/atualiza/repara; dados de usuário preservados, rollback, ícone consistente, idioma PT-BR/EN, tutorial primeira execução e botão Importar padrões. Release com hash, capturas reais, manual e changelog; sem links de download fictícios. Testar VM limpa, atualização e desinstalação. Licença do produto a definir pelo autor.
Normas: [Protocolo Universal](PROTOCOLO.md), [PTSA v1.0](PTSA_PROTOCOLO_V1.0.md).

## 9. Registro de publicação
Consulta ao GitHub retornou ausência do repositório de produto; o conector dispõe de escrita de arquivos em repositórios existentes, mas não de criação de repositório. Não atribuir o bloqueio à conta sem resposta específica da API de criação. O registro documental em DOCUMENTA-O-BASE é independente. Após disponibilização do repositório correto, importar histórico e código fonte do pacote local, conferir licenças e dados públicos, executar CI, verificar commits e manter releases como candidatas até homologação. Nenhum número definitivo do catálogo foi reservado nesta ficha para evitar conflito com inclusões paralelas.


## 10. Continuidade V0.5.0-dev — 17/12/2026
Desenvolvimento local incremental sobre o ZIP V0.4, preservado para rollback. Novos módulos `src/unified-skin.js` e `src/glb-export.js`, integrados à bancada Rig 3D & Keyframes. Superfície conectada por união implícita de cápsulas/triangulação por tetraedros, índices compartilhados e pesos normalizados; modo de segmentos anterior mantido. Diagnóstico de componentes, bordas abertas, arestas não-manifold e orientação. Pincel por clique na face visível, raio no espaço de repouso, influência do osso selecionado, mapa de pesos e undo de até 20 operações. Regenerar/trocar corpo substitui edições; exportar antes. Exportação binária glTF 2.0 com geometria, normais, juntas, pesos, matrizes inversas de bind e clipe amostrado a 30 Hz mais keyframes; [especificação Khronos](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html). Não há importador GLB nesta rodada.
**Evidências locais:** baseline 30/30; 38/38 testes Node após alterações; nove configurações de topologia (3 corpos × 3 raios), 60 poses adicionais e três GLBs examinados estruturalmente. Chromium: regressão das 12 abas, três corpos unificados, pintura por clique, undo exato, pose, exportação/reimportação JSON, download GLB animado, zero exceções JS. Leitura independente geométrica via trimesh 4.11.1: exemplo humanoide 9.004 vértices, 18.012 faces, uma geometria fechada, 15 juntas e quatro canais no JSON do GLB (661.324 bytes). Trimesh não validou reprodução do skin/clipe. Evidências no pacote local `ANIMA-0.5.0-dev-local.zip`; manifesto SHA-256 verificado. Não houve envio do pacote ou dos binários.
**Limites:** superfície procedural não anatômica; topologia de repouso não comprova ausência de interpenetração em movimento; pintura por clique, não arraste contínuo. Godot, Ozz, Recast, LimboAI, GLB importação e reprodução externa, física, aprendizado, SDK e instalador ainda pendentes. Repositório próprio novamente consultado e retornou 404; não há ação de criação de repositório no conector. V0.5 é uma versão experimental local, não homologada.


## 11. Continuidade V0.6.0-dev — Rodada 1/5

- Node: 46/46, baseline 38/38. Chromium: 13 abas, importação de dois GLB procedurais, retarget, relatório e navmesh; zero exceções finais.
- Importação GLB/glTF, skin, clipes e retarget de rotações; limites genéricos por nome, sem calibração anatômica ou root motion. Proporções diferentes no alvo procedural.
- Kenney Mini Characters CC0: originais de https://github.com/shorepine/kenney/tree/main/3d/mini-characters ; female-c (1322 vértices, 732 faces), male-a (1259, 723); ambos 7 juntas, 32 clipes. Testados com os módulos exatos da prévia no runtime JS do conector; walk, 7 juntas mapeadas, 6 canais de rotação, 22 amostras. Não foram incorporados os arquivos externos ao repositório. Fonte oficial: https://kenney.nl/assets/mini-characters .
- Cruzamentos estritos por quadro: origem procedural 90/121 (max 282 pares), destino 92/121 (max 313); limite x0,10: 92/121 (max 13); x0,03: 0/121 (max 0), 440 amostras limitadas, forte perda de movimento. Não é correção definitiva. Kenney origem 22/22 (max 658), retarget 22/22 (max 906), repouso 458/535 pares. Não passou na certificação; profundidade de autointerseção N/D. Controle de dois sólidos fechados 18/31, profundidade amostrada 0,14 unidade; após deslocamento 0/31, 0 unidade. Detector sem garantia de coplanaridade/CCD.
- Navmesh própria planar, 268 triângulos, corredor 25 triângulos, 14,778174593 unidades, rota verificada sem entrar no interior dos obstáculos. A* preservado, não há Recast nem locomoção contínua validada.


**Código autocontido efetivamente publicado:** [pasta V0.6](projetos/ANIMA/v0.6/README.md), [prévia](projetos/ANIMA/v0.6/ANIMA-previa.html), commit ab9b6c1387caa8a85e1ce169963f23b9be4ea740, blob 44b4e5e747670be895c0f7fa2f952b9db9d39351 conferido. [Captura Kenney](projetos/ANIMA/v0.6/captura-kenney.svg), commit 90d332c6c715b3d8c90e49afda9dd1cd155b4cba. Pacote modular local e versões antigas preservadas por SHA-256. Repositório definitivo não localizado na consulta; sem instalador nem homologação. Próxima rodada prioriza correção geométrica sem perda do movimento e validação de colisões, IK 3D e locomoção.
