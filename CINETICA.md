# CINÉTICA Studio — Motor Universal de Movimento e Física

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV63%20-%20CIN%C3%89TICA/INV63-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20CIN%C3%89TICA.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV63 - CINÉTICA](imagens-dos-programas/INV63%20-%20CIN%C3%89TICA/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (esfera metálica com órbitas luminosas) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.

**Autor e idealizador:** Douglas Corrêa Cavasso  
**Data:** 17/12/2026 | **Prioridade:** Altíssima | **Versão experimental local:** 0.5.0  
**Repositório próprio previsto:** `douglascorreacavasso/CINETICA-Motor-Universal-de-Fisica`. Busca sem resultado e consulta direta 404. A conexão atual não oferece criação de repositórios; esta ficha não equivale à publicação do código.

## Objetivo e independência
Motor compartilhado e laboratório científico para simulação de corpos rígidos, articulados e deformáveis: movimento, forças, torque, contatos, colisão, gravidade, atrito, elasticidade, papel, tecidos, líquidos, vento, veículos e mecanismos. Nome relacionado ao movimento e forças. Independência evita duplicação de motores nos programas consumidores.

## Arquitetura
```mermaid
flowchart TD
 A[Studio local / CLI / consumidor autorizado] --> B[Contrato de cena SI e validação]
 B --> C[Orquestração e seleção por capacidades]
 C --> D[Solver de referência experimental]
 C -.-> E[MuJoCo / Drake / SOFA]
 C -.-> F[IPC / C-IPC / Jolt / Chrono / Newton]
 D --> G[Resultados e telemetria]
 E -.-> G
 F -.-> G
 G --> H[Validação independente e comparação]
 H --> I[Memória SQLite / JSON / evidências]
 I --> J[Relatório e exportação]
 J -.-> K[Programas consumidores]
```
Linhas tracejadas: integração prevista. Contrato futuro: esquema versionado, unidades SI, eixos, geometria, massa/inércia, propriedades, condições de contorno, forças, contatos, passo, tolerâncias, semente, capacidades, versão/licença, timeout e estado do resultado. Workers isolados e limites CPU/RAM/GPU. Sem substituição silenciosa ou execução de código arbitrário importado. Comparar resultados somente quando as hipóteses forem compatíveis.
36 módulos planejados: Core, Time, Motion, Gravity, Forces, Torque, Collision, Contact, CCD, Friction, Rigid, Soft, Joints, Skeleton, Balance, Elastic, Plastic, Fracture, Paper, Cloth, Rope, Fluid, Air, Flight, Terrain, Vehicle, Tracks, Materials, Energy, Sensors, Benchmark, Learning, Memory, Validation, Bridge, Orchestrator.

## Pesquisa e reaproveitamento (33 candidatos)
Mimetismo funcional da organização de Webots, Gazebo, MuJoCo Studio, SOFA, Blender e ParaView. Código de interface próprio, não fork. Integrar bibliotecas/adaptadores e não fundir códigos indiscriminadamente.

| Tecnologia | Fonte | Aplicação |
|---|---|---|
| Webots | https://github.com/cyberbotics/webots | Interface e robótica |
| Gazebo Sim | https://github.com/gazebosim/gz-sim | Arquitetura modular |
| MuJoCo | https://github.com/google-deepmind/mujoco | Dinâmica articulada |
| Drake | https://github.com/RobotLocomotion/drake | Controle e dinâmica |
| SOFA | https://github.com/sofa-framework/sofa | Deformáveis e FEM |
| Chrono | https://github.com/projectchrono/chrono | Veículos e esteiras |
| Jolt | https://github.com/jrouwe/JoltPhysics | Física interativa |
| Bullet | https://github.com/bulletphysics/bullet3 | Colisões |
| Newton | https://github.com/newton-physics/newton | Solvers GPU |
| Warp | https://github.com/NVIDIA/warp | Kernels paralelos |
| PhysX | https://github.com/NVIDIA-Omniverse/PhysX | Contatos e dinâmica |
| Rapier | https://github.com/dimforge/rapier | Física 2D/3D |
| PositionBasedDynamics | https://github.com/InteractiveComputerGraphics/PositionBasedDynamics | Restrições e tecidos |
| IPC Toolkit | https://github.com/ipc-sim/ipc-toolkit | Contato e CCD |
| Codim-IPC | https://github.com/ipc-sim/Codim-IPC | Superfícies finas e espessura |
| Rigid IPC | https://github.com/ipc-sim/rigid-ipc | Contatos rígidos |
| SWOMPS | https://drsl.engin.umich.edu/software/swomps-package/ | Origami |
| SPlisHSPlasH | https://github.com/InteractiveComputerGraphics/SPlisHSPlasH | Líquidos |
| DualSPHysics | https://github.com/DualSPHysics/DualSPHysics | Fluido-sólido |
| DSPHChronoLib | https://github.com/DualSPHysics/DSPHChronoLib | Ponte fluido/mecanismo |
| SofaPython3 | https://github.com/sofa-framework/SofaPython3 | Bindings |
| Menagerie | https://github.com/google-deepmind/mujoco_menagerie | Modelos robóticos |
| PolyFEM | https://github.com/polyfem/polyfem | Elementos finitos |
| Box2D | https://github.com/erincatto/box2d | Física 2D |
| Blender | https://projects.blender.org/blender/blender | Edição 3D |
| Gmsh | https://gmsh.info/ | Malhas |
| OpenFOAM | https://openfoam.org/ | Aerodinâmica |
| OpenModelica | https://openmodelica.org/ | Sistemas físicos |
| CalculiX | https://www.dhondt.de/ | Estruturas |
| Code_Aster/Salome-Meca | https://code-aster.org/ | Engenharia |
| ParaView | https://gitlab.kitware.com/paraview/paraview | Visualização |
| openCFS | https://www.opencfs.org/ | Multifísica |
| FMI | https://fmi-standard.org/ | Co-simulação |

Nenhum motor externo homologado. Priorizar MuJoCo e IPC/C-IPC; depois Drake/SOFA, Jolt/Chrono, Newton/Warp e fluido/CFD. Revisar licenças, dependências e modelos nas versões fixadas; licença própria pendente. Não redistribuir terceiros sem auditoria.

## Identidade e interface
Ícone original de esfera metálica com órbitas luminosas, SVG/PNG/ICO no pacote local. Grafite #08111C, azul petróleo #111F2E, ardósia #294253, ciano #62DFEB, azul elétrico #4C91FF, prata #C7D5DE, menta #6CE5B4, âmbar #F5BB78. Navegação lateral, viewport, árvore, inspetor físico, controles e telemetria.
| Bancada | Estado local |
|---|---|
| Laboratório | Esferas, forças e movimento |
| Corpos e contatos | Colisões discretas |
| Articulações | Vínculos de distância, sem juntas rotacionais |
| Deformáveis e papel | Rede experimental de partículas |
| Materiais e forças | Massa, atrito, restituição e forças |
| Multifísica | Planejamento |
| Motores | Inventário e qualificação analítica |
| Comparação | Refinamento temporal do mesmo solver |
| Validação | Métricas, varredura de esferas e triagem de painéis |
| Experiências | SQLite e JSON |
| Integrações | Contratos planejados |

## Evolução e evidências
V0.1: solver de esferas. V0.2: vínculos XPBD experimentais, cinco cenários, GUI legada e histórico. V0.3: Studio 11 abas, API loopback, ícone e catálogo. V0.4: qualificação analítica e varredura contínua de esferas; adaptador MuJoCo escrito, biblioteca indisponível.

V0.5: triagem de dois painéis triangulares móveis. Projeções dos vértices nos extremos de cada intervalo limitam a trajetória linear inteira em eixos fixos. Subdivisão temporal retorna intervalos candidatos quando não demonstra separação. Folga = meia soma de espessuras + margem. Estados possible_contact e screened_clear. Diagnóstico conservador aproximado, não prova formal em ponto flutuante, não confirmação de colisão, não resolução física, não CCD completo de malhas. Falsos positivos possíveis. Acrescentados API e controle da aba Validação. Nenhuma correção dos passos 20/21 do barco demonstrada.

Testes efetivamente reexecutados nesta sessão: baseline 42 coletados, 41 aprovados, 1 ignorado; V0.5 51 coletados, 50 aprovados, 1 ignorado (MuJoCo). Nove novos testes incluindo 100 cruzamentos e 100 desvios sintéticos em testes parametrizados. Sintaxe JS verificada. 32 verificações UI aprovadas e 11 abas capturadas na V0.5, Chromium Linux com ativos reais inline e ponte de teste para API HTTP loopback. Não é homologação Windows; capturas anteriores preservadas. Não contar casos como ciclos PTSA. Sem homologação Windows/GPU/consumidores.

## Integrações previstas
ORIGAMI: IPC/C-IPC/SWOMPS, espessura, vincos, auto-contato; testar barco 20/21 e máscaras reais. ROBOFICINA: MuJoCo/Drake/SOFA. Mesa3D: Jolt/IPC. PLAYER: Jolt/Rapier/Box2D. Studio Games: Jolt/Chrono/fluidos. XODÓ: MuJoCo/Chrono, locomoção e esteiras. MATERIA: propriedades; HEFESTO: estruturas; ÂNIMA: animação; PRÁXIS: controle; ONÍRIA: previsão; MNEMOS: memória; CERBERUS: validação; VOTRA: observação; CAIN Autotelic e MORFOGÊNESE: experimentação. Nenhuma integração operacional com consumidores nesta rodada.

## Execução e distribuição
Python 3.10+, `python -m cinetica.workbench` ou `iniciar-studio.bat`. Interface em navegador local loopback. `python -m unittest discover -s tests -v`. Triagem: `python -m cinetica.panels`. Banco V0.5 separado de V0.4. Não publicar bancos pessoais, tokens ou segredos. Não aplicar em decisões reais de engenharia sem validação independente. Meta Windows x64 instalador único EXE/MSI, atualização, rollback, ícone consistente e index raiz apenas download/aviso desktop. Ainda sem instalador homologado.

## Plano de continuidade
1. Criar repositório próprio quando ferramenta/permissão estiver disponível; publicar código, documentação e evidências verificadas, preservando versões.
2. MuJoCo real: qualificar contato, articulação e controle; comparar com referências independentes.
3. IPC/C-IPC: malhas, espessura, auto-contato, trajetória completa, testes reais ORIGAMI.
4. Drake/SOFA e Jolt/Chrono, contratos e testes de capacidade.
5. Newton/Warp, fluidos/CFD, FMI, memória e calibração sem alterar leis físicas.
6. API/SDK para consumidores, CI Windows/Linux, energia, penetração, convergência, estabilidade, desempenho e regressões.
7. Capturas reais, documentação Word cumulativa, instalador, release após homologação.

Aplicar Protocolo Universal e [PTSA](PTSA_PROTOCOLO_V1.0.md), ainda não certificados. Este Markdown é a ficha técnica inicial e não substitui documentação Word ilustrada nem o pacote local.

Pacote local V0.5 finalizado com SHA-256 por arquivo, integridade ZIP verificada e index raiz de apresentação desktop (sem link de instalador inexistente).


## Rodada 06 — V0.6.0 (17/12/2026)
Base V0.5 preservada. Novo auditor angular de painéis triangulares rígidos em eixo único contra faces fixas. Triagem por caixas delimitadoras e projeções; folga inflada pelo limite de interpolação r*delta²/8. Identifica pares e intervalos candidatos e sugere ângulo anterior ao primeiro candidato; exclusões explícitas impedem autorização de avanço. Rejeita faces inválidas, degeneradas, duplicadas e vértices compartilhados fora do eixo. Não avalia contatos internos a cada grupo, condição inicial completa, vinco físico, deformação ou resposta de contato. Contato no próprio vinco pode bloquear o movimento. Não é CCD exato nem certificação de segurança.

API local fold_demo/fold_audit, CLI python -m cinetica.folds examples/fold-audit.json, importação JSON na aba Validação. Identidade e 11 abas preservadas. Banco runs-v06.sqlite separado. Exemplo sintético: 30° e -90° sem candidato na triagem; pedido 180° encontra possível contato e sugere 84,375°. Não corresponde às dobras reais do barco. 

Regressão reexecutada: baseline 51 testes (50 aprovados, 1 ignorado); V0.6 63 testes (62 aprovados, 1 ignorado por MuJoCo indisponível). 12 testes novos, incluindo 500 verificações sintéticas do limite de interpolação e 11 posições de obstáculo. 34 verificações UI e 11 capturas Chromium Linux com ponte HTTP de teste. ZIP local com 150 arquivos, verificado por SHA-256 e teste ZIP. Nova tentativa de instalação MuJoCo sem distribuição disponível. Sem homologação de motores externos, Windows/GPU ou programas consumidores.

Preparação de distribuição: controlador Tk launch_studio.py e receitas específicas do Studio (PyInstaller/Inno Setup), com ícone e ativos locais. Não compiladas no Windows; não há instalador executável homologado. Repositório próprio novamente consultado e retornou 404; conexão atual não oferece criação de repositórios. Código permanece no ZIP local. Próximos critérios: tratamento de vincos e auto-contato, testes de malhas reais ORIGAMI 20/21 e máscaras, IPC/C-IPC, integração comprovada dos demais motores, contrato de consumidores, CI e homologação Windows, publicação própria e PTSA. Nenhuma alteração nos programas consumidores.

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 63

1. Empacotar como plugin do Ateliê de Motores (contrato de entrada/saída, parâmetros, testes). Por quê: pedido direto: um programa de motores, não uma tela por motor
2. Publicar no GitHub o código que hoje está só no PC/DOCUMENTA-O-BASE. Por quê: o repositório está vazio
3. Publicar o código local (V0.4/V0.5) no repositório. Por quê: README/ficha dizem que existe localmente
4. Definir interface e primeira tela. Por quê: sem tela
5. Integração com MNEMOS e o grafo do Nerael. Por quê: são motores do ecossistema

### Da análise da estrutura do código

1. **Alta.** Achar o código no seu PC e enviar. Por quê: Consta só como 'pacote local'. Se o disco falhar, perde-se.
