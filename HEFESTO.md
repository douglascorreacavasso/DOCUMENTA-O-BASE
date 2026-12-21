# HEFESTO — Motor de Engenharia Generativa

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV77%20-%20HEFESTO/INV77-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20HEFESTO.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV77 - HEFESTO](imagens-dos-programas/INV77%20-%20HEFESTO/LEIA-ME.md) · 0 imagens.


**Idealizador: Douglas Corrêa Cavasso. Registro técnico: 17/12/2026. Versão candidata local: 0.6 alpha. Prioridade: altíssima.**

## Estado da publicação
A busca na conta do autor não retornou HEFESTO e a consulta direta a `douglascorreacavasso/HEFESTO-Engenharia-Generativa` retornou HTTP 404. Nome reservado no planejamento, não repositório confirmado. O conector disponível permite publicar arquivos em repositórios existentes, mas não criar repositório; não foi possível confirmar se a restrição anterior do GitHub continua. Código e pacote local das versões anteriores preservados. Este documento registra a iniciativa no DOCUMENTA-O-BASE, não substitui o repositório próprio ou a homologação.

## Objetivo, classificação e identidade
Motor independente e aplicativo desktop local Windows x64 (alvo; instalação ainda não homologada), offline após dependências. Recebe dimensões, função, cargas, vínculos, material e limites de fabricação; gera alternativas, verifica geometria, calcula desempenho, compara soluções, otimiza e exporta peças para avaliação. Beneficiários prioritários: Mesa3D, ROBOFICINA, SCAN3D e ORIGAMI. Slogan: Da necessidade à forma. Da forma à fabricação. Nome inspirado em Hefesto, associado à forja. Paleta Forja Digital: grafite #101418, aço #1B252D, painel #202D36, laranja #FF9C42, dourado #FFD18C, ciano #58D4DE, verde #7BE0B4, coral #F4A393, branco #E9EFF1. Ícone próprio: bigorna, sólido incandescente e hexágono; PNG/SVG/ICO no pacote local. Interface própria inspirada na organização de FreeCAD/Ribbon/FEMbyGEN, sem incorporar seu código nesta etapa. Entrada: `python -m hefesto --gui`. CLI: `python -m hefesto --input examples/braco_400mm.json --output minhas_rodadas`. Instalação experimental por Python, Tk e dependências; EXE/MSI e atualização/rollback ainda não homologados.

## 14 bancadas — estado
1. Visão geral: ativa.
2. Forja generativa: quatro famílias de vigas, triagem analítica e seleção.
3. Oficina paramétrica: CadQuery/OCCT, sólido e inspeção.
4. Laboratório de resistência: FEM 1D e HEX8 3D experimental, mapas VTK.
5. Laboratório de materiais: comparação de propriedades ilustrativas, não banco certificado.
6. Mecanismos: amostra CAD, sem solver de mecanismo.
7. Montagem: demonstração, sem restrições/colisões operacionais.
8. Biomimética: painel alveolar demonstrativo, sem topologia.
9. Evolutivo: Pareto existente; busca dimensional ampliada na CLI 0.4.
10. Engenharia reversa: importação e inspeção STEP; reconstrução de nuvens pendente.
11. Fabricação: exportação STEP/STL; macro FreeCAD não executada; sem envio à máquina.
12. Biblioteca: catálogo das famílias existentes.
13. Aprendizado: histórico SQLite, sem treinamento autônomo.
14. Modo aula: flexão linear de vigas; expansão pendente.

## Arquitetura e 28 capacidades
Entrada de requisitos versionados → geração paramétrica → validação dimensional e geométrica → triagem analítica → malha → FEM → verificação de equilíbrio e convergência → Pareto → regeneração → validação de fabricação → revisão humana → exportação e memória. Falhas retornam ao gerador, sem aprovação automática para uso físico.
Capacidades: (1) engenharia generativa, (2) modelagem paramétrica, (3) engenharia reversa, (4) mimetismo estrutural, (5) otimização topológica, (6) mecânica, (7) materiais, (8) estrutural, (9) térmica, (10) dinâmica, (11) modular, (12) montagem, (13) colisões, (14) biomimética, (15) evolutiva, (16) impressão 3D, (17) CNC, (18) corte/dobragem, (19) biblioteca de componentes, (20) biblioteca de materiais, (21) laboratório experimental, (22) aprendizado contínuo, (23) qualidade, (24) custos, (25) documentação, (26) integração universal, (27) aula, (28) histórico. Não confundir capacidade especificada com implementação.
Camadas: UI Tk e render VTK; contratos de requisitos/candidatos/resultados em N/mm/MPa/g; núcleo CAD CadQuery/OCP; triagem e simulação NumPy/SciPy; armazenamento SQLite e artefatos por execução UUID; adaptadores externos isolados com versionamento, licenças, timeout, logs, hashes e testes. Formatos ativos STEP/STL, JSON/CSV, VTU/INP; previstos IGES, DXF, SVG, 3MF, PLY, OBJ, GLB, G-code, PDF. Exportações para fabricação física exigem validação independente.

## Pesquisa de tecnologias — catálogo de 36 candidatos
Geometria e UI: [FreeCAD](https://github.com/FreeCAD/FreeCAD), [Ribbon](https://github.com/APEbbers/FreeCAD-Ribbon), [CadQuery](https://github.com/CadQuery/cadquery), [OCP](https://github.com/CadQuery/OCP), [CQ-editor](https://github.com/CadQuery/CQ-editor), [build123d](https://github.com/gumyr/build123d), [VTK](https://github.com/Kitware/VTK), [PyVista](https://github.com/pyvista/pyvista), [PyVista CAD](https://github.com/pyvista/pyvista-cad), [OCP Tessellate](https://github.com/bernhard-42/ocp-tessellate), [Trimesh](https://github.com/mikedh/trimesh), [Manifold](https://github.com/elalish/manifold), [Open3D](https://github.com/isl-org/Open3D).
Mecânica: [OndselSolver](https://github.com/Ondsel-Development/OndselSolver), [FCGear](https://github.com/looooo/FCGear), [Fasteners](https://github.com/shaise/FreeCAD_FastenersWB), [SheetMetal](https://github.com/shaise/FreeCAD_SheetMetal), [Lattice2](https://github.com/DeepSOIC/Lattice2), [CurvesWB](https://github.com/tomate44/CurvesWB).
Generativa e simulação: [FEMbyGEN](https://github.com/Serince/FEMbyGEN), [BESO](https://github.com/calculix/beso), [TopOptLab](https://github.com/stefanhiemer/topoptlab), [TopologyOptimization](https://github.com/shIxx01/TopologyOptimization), [scikit-fem](https://github.com/kinnala/scikit-fem), [pymoo](https://github.com/anyoptimization/pymoo), [OpenMDAO](https://github.com/OpenMDAO/OpenMDAO), [FrontISTR](https://github.com/FrontISTR/FEM_FrontISTR), [CalculiX Windows](https://github.com/GeneralElectric/CalculiX), [Elmer](https://github.com/ElmerCSC/elmerfem), [Chrono](https://github.com/projectchrono/chrono), [libfive](https://github.com/libfive/libfive).
Fabricação: [FullControl](https://github.com/FullControlXYZ/fullcontrol), [PrusaSlicer](https://github.com/prusa3d/PrusaSlicer), [OpenCAMLib](https://github.com/aewallin/opencamlib), [lib3mf](https://github.com/3MFConsortium/lib3mf), [FreeCAD LibPack](https://github.com/FreeCAD/FreeCAD-LibPack).
Fora do GitHub: [FreeCAD distribuição](https://www.freecad.org/download/), [OCCT](https://occt3d.com/), [VTK GitLab](https://gitlab.kitware.com/vtk/vtk), [Gmsh](https://gmsh.info/), [CalculiX](https://www.dhondt.de/), [SALOME](https://www.salome-platform.org/), [code_aster](https://www.code-aster.de/), [Elmer CSC](https://docs.csc.fi/apps/elmer/), [ParaView](https://www.paraview.org/), [DTU TopOpt](https://www.topopt.mek.dtu.dk/), [NIST AM-Bench](https://www.nist.gov/ambench), [OpenFOAM](https://openfoam.org/), [FrontISTR GitLab](https://gitlab.com/FrontISTR-Commons/FEM_FrontISTR). Algumas são fontes alternativas do mesmo projeto. Candidatos de pesquisa anteriores, não auditoria de licenças nem nova verificação individual de disponibilidade. Antes de incorporar: auditar licença, manutenção, compatibilidade e desempenho, preservar avisos; distinguir biblioteca, adaptador de processo e referência visual.
Integração prioritária: CadQuery/OCCT + VTK (ativos); FreeCAD e CalculiX (interoperabilidade inicial, execução pendente); Gmsh + CalculiX + PyVista (malha e validação); FEMbyGEN + pymoo + OpenMDAO (geração/otimização); BESO/TopOpt (topologia); FullControl + PrusaSlicer + lib3mf (fabricação); Open3D/Trimesh (reconstrução); Ondsel/Chrono (mecanismos); SheetMetal (dobras); Elmer/code_aster (multifísica). Não fundir binários/licenças indiscriminadamente.

## Ecossistema próprio
Mesa3D: fabricação; ROBOFICINA: robótica; SCAN3D/MIMESIS/OTA/OCROTA/VOTRA: reconstrução e medidas; ORIGAMI: planificação e dobras; MATERIA: propriedades físicas; CINÉTICA: dinâmica; MERE/PRÁXIS: mecanismos e uso; GÊNESIS/MORFOGÊNESE: formas evolutivas; MNEMOS/MRC: aprendizado e padrões; HEUREKA/ONÍRIA: investigação e previsão; CERBERUS: validação; CAIN Autotelic: experimentação; XODÓ/PLAYER/Studio Games: aplicação de peças; Arquiteto Infinity/RIP Studio: orquestração. Contratos previstos, conexões externas não comprovadas.

## Evidências e desenvolvimento local
0.1: geração paramétrica, triagem, STEP/STL, histórico.
0.2: 14 bancadas, VTK, pesquisa e capturas em Linux.
0.3: HEX8 de integração completa 2×2×2, malhas estruturadas em vigas retangulares maciças/tubulares, elasticidade isotrópica linear, engaste ideal, força transversal distribuída; três refinamentos, deslocamento, von Mises, reações e exportação. Caso H002, L=400, seção 35×45, parede 2 mm, força 19,62 N, E=2000 MPa, ν=0,30 ilustrativos. Flecha analítica 2,385356 mm; FEM grosso/médio/fino 2,234653/2,381229/2,426798 mm. Diferença média-fina 1,88%, fina-analítica 1,74%. Sem confirmação externa ou física.
0.4: acrescentada busca dimensional discreta determinística (largura, altura, diâmetro e parede, respeitando envelope), candidatos originais preservados, triagem e fronteira de Pareto, JSON por rodada. CLI `python -m hefesto --input examples/braco_400mm.json --optimize 8 --output minhas_rodadas`. Execução real local: 668 alternativas, 341 atendem à triagem, 28 não dominadas; candidato O00056 com 112,34 g, flecha 4,579 mm, contra referência H002 154,43 g e 2,385 mm. Redução de massa analítica de aproximadamente 27,3%, com aumento de flecha. 32 testes automatizados aprovados em Linux (25 anteriores + 7 novos). Não é ótimo global nem otimização topológica; função nova CLI, UI e capturas 0.3 preservadas. Propriedades ilustrativas; não usar como aprovação física.

## Roteiro e critérios de aprovação
1. Fundação e identidade — alpha local. 2. CAD, UI e histórico — alpha local. 3. FEM 3D — experimental. 4. Busca dimensional — CLI experimental. 5. Executar FreeCAD/FEMbyGEN e CalculiX e comparar resultados independentes; Gmsh para geometrias arbitrárias; avaliar elementos quadráticos e convergência de tensões. 6. Topologia e treliças; otimização robusta/materiais reais. 7. Montagens, restrições, colisões, mecanismos. 8. Engenharia reversa. 9. Fabricação FullControl, CNC e dobragens com validação. 10. Aprendizado e integrações. 11. CERBERUS, testes de estresse, acessibilidade e regressão. 12. PTSA e PROTOCOLO UNIVERSAL, index raiz como vitrine desktop, licença, manifesto, histórico, logs e capturas reais. 13. Instalador único Windows x64, detectar atualização, preservar dados, rollback, Windows limpo, distribuição GitHub Releases e documentação cumulativa.
Critérios: validade geométrica, equilíbrio e resíduos, convergência e comparação independente, rastreabilidade, limites de memória/tempo, cancelamento, testes de regressão, integridade SHA-256, ensaio físico e revisão profissional quando necessário. Sem fadiga, flambagem, torção, contatos, plasticidade, anisotropia, carga dinâmica ou certificação no solver atual. Nenhum instalador final nem conformidade integral comprovada.

## Documentos e preservação
Pacote local 0.3 contém README, docs 01–06 (arquitetura, pesquisa, validação, matriz de integração, interface e contratos, FEM), fluxograma DOT/PNG/SVG, 14 capturas reais, testes, exemplos e código. A versão 0.4 mantém esse histórico e adiciona o motor de busca, testes e evidência. A publicação do pacote completo no futuro repositório próprio permanece pendente. Este registro usa Markdown sem numeração definitiva para evitar colisão com outras iniciativas em cadastro simultâneo. Normas: [PROTOCOLO](PROTOCOLO.md) e [PTSA](PTSA_PROTOCOLO_V1.0.md).


## Rodada 05 — 0.5 alpha (17/12/2026)
Continuidade do pacote local 0.4, preservado. Busca dimensional incorporada à bancada evolutiva: amostras, Pareto, seleção, CAD e exportação. Laboratório biomimético: painel CAD original preservado, novo solver próprio SIMP 2D Q4 de tensão plana, filtro de densidade, critérios de otimalidade, E mínimo relativo 1e-6, penalização 3, faixas laterais sólidas, fração configurável 25–90%, JSON/CSV. Referência metodológica: Andreassen et al. (2011), DOI 10.1007/s00158-010-0594-7; https://www.topopt.mek.dtu.dk/apps-and-software/efficient-topology-optimization-in-matlab . Não é incorporação de código DTU nem benchmark independente. CLI: `python -m hefesto --topology 0.45 --output minhas_rodadas`.
Caso de referência 400×45 mm, espessura 35 mm, carga 19,62 N, E=2000 MPa, ν=0,30 ilustrativos: 640 elementos Q4, 40 iterações, fração média 45%; compliance inicial 184,143780 N·mm, final 41,911249 N·mm (redução 77,24% frente à inicialização de mesma fração), maciço 15,430913 N·mm; reação 19,62 N, resíduo relativo 8,92e-12. Campo de densidades relaxadas, não CAD fabricável; sem restrições de tensão ou certificação.
Verificação interna CAD/HEX8 do O00056: CAD válido, 1 sólido, volume 88457,142857 mm³, massa 112,340571 g. Flecha grossa/média/fina 4,127472 / 4,482726 / 4,587576 mm; tensão equivalente máxima na fina 3,537368 MPa. Diferença média–fina 2,29% na flecha e 2,89% na tensão máxima; fina–analítica 0,19% em flecha. Sem comparação com solver externo ou validação física.
Evidências locais: 39/39 testes automatizados em Linux (32 anteriores e 7 novos), smoke GUI, 14 capturas 1600×1000, relatório CAD/FEM, exportações STEP/STL/VTU/INP e densidades JSON/CSV. 148 arquivos no manifesto SHA-256 (excluindo o próprio manifesto). Pacote HEFESTO_0.5_alpha_local.zip, documentação interna docs/08_RODADA_05_TOPOLOGIA.md. GUI ainda síncrona durante cálculos.
Busca pelo repositório próprio novamente sem resultados. Somente a documentação está publicada aqui; código e evidências permanecem no pacote local. Pendentes: execução externa FreeCAD/CalculiX/FEMbyGEN/Gmsh, topologia 3D e reconstrução CAD, montagens e colisões, engenharia reversa, fabricação FullControl/CNC, aprendizado, homologação Windows, instalador e revisão integral PTSA/PROTOCOLO UNIVERSAL. Não declarar conclusão.


## Rodada 06 — 0.6 alpha (17/12/2026)
**Gate parcial, não liberar Rodada 07.** Pacote local HEFESTO_0.6_alpha_local.zip, versões 0.4/0.5 preservadas. 47/47 testes locais Linux (39 regressões + 8 novos); 14 bancadas e janela de validação capturadas em execução (15 imagens). Não há teste Windows limpo nem homologação física.

### Validação canônica efetivamente executada
Tolerância estrita <5%, erro absoluto relativo à referência. Viga H002 tubular L=400 mm, 35×45 mm, parede 2 mm, E=2000 MPa, ν=0,30, força distribuída 19,62 N. Malha fina 6912 HEX8, 9360 nós.
| Caso / métrica | HEFESTO | Referência analítica | Erro % |
|---|---:|---:|---:|
| Viga, flecha ponderada mm | 2,426798 | 2,385356 | 1,7373 |
| Viga, média absoluta σxx nas fibras externas centrais MPa | 0,948257 | 0,953188 | 0,5173 |
| Barra, alongamento mm | 0,500000 | 0,500000 | <1e-9 |
| Barra, tensão axial máxima MPa | 10,000000 | 10,000000 | <1e-9 |
| Barra, contração lateral mm | 0,007500 | 0,007500 | <1e-9 |
| Furo Kirsch, tensão tangencial na coroa MPa | 30,650405 | 30,000000 | 2,1680 |

Viga grossa: flecha 2,234653 mm, erro 6,3178%; tensão média central erro 7,8343% (reprovada). Média 2,381229 mm, erros 0,1730% e 1,8773%; fina conforme tabela. Refinamento resolve os dois indicadores deste caso; possível shear locking em HEX8 totalmente integrado. Não confundir σxx de flexão no meio da viga com von Mises máximo no engaste. Barra/furo exercitam os mesmos kernels de elasticidade, forma e deformação, com montagem auxiliar de benchmark; não são suporte geral a malhas arbitrárias na GUI. Kirsch: deformação plana (uz=0), quarto de anel R/a=10, tração analítica de Kirsch na fronteira externa, tensão remota 10 MPa, malhas 288/1344/4608 elementos com erros 4,8778/3,2904/2,1680%; não é placa retangular finita de bordas uniformemente tracionadas.

### CalculiX / FreeCAD
| Caso H002 | HEFESTO | CalculiX | Erro |
|---|---:|---|---|
| Flecha ponderada mm | 2,426798 | Não executado | N/D |
| Máximo von Mises nos pontos de Gauss MPa | 2,137196 | Não executado | N/D |

Executáveis ausentes e instalação/download bloqueados por falha de resolução DNS. Nenhum resultado externo fabricado. Foram implementados e empacotados: STEP/INP (C3D8, mesmos vínculos e cargas nodais), hashes SHA-256, forças, macro FreeCAD com validade/volume/dimensões/versão/FCStd, conector subprocess ccx com timeout, parser DAT que exige passo final e todos os pontos de Gauss e nós, comparação percentual e JSON/CSV, script PowerShell de instalação e instruções. Parser testado por fixture sintética, não confundir com execução externa. FreeCAD é verificação de interoperabilidade (compartilha OCCT), não segundo solver. CalculiX comparação com mesma malha, não verificação de discretização independente. Comandos no pacote: `python tools/validate_round06.py --output validacoes --ccx CAMINHO_DO_CCX` ou `--existing PASTA_DA_RODADA --ccx CAMINHO_DO_CCX`. Download oficial https://www.dhondt.de/ e FreeCAD `winget install --exact --id FreeCAD.FreeCAD`. Windows não testado.

### SIMP 2D e decisão
Compliance analítica maciça 15,449072 N·mm. Q4 48×8: 15,330205 (0,7694%); 80×12: 15,479131 (0,1946%); 120×20: 15,530141 (0,5247%). Compliance otimizada a 45%: 51,949975 / 36,924707 / 30,965592 N·mm, variação média–fina 16,14% em relação à média. Raio do filtro varia com tamanho de elemento; não é estudo de convergência física controlado. Falta sensibilidade por diferenças finitas, filtro de comprimento físico fixo, referência SIMP independente e reanálise binarizada. FEM 3D e SIMP 2D continuam experimentais. Rodada 07 não iniciada por instrução explícita.

### Estado 01–16
01–02 concluídas no escopo alpha; 03 experimental, verificação canônica parcial; 04 implementada alpha; 05 busca visual implementada/SIMP experimental; 06 parcial (externos pendentes); 07 bloqueada; 08 montagens e colisões pendente; 09 engenharia reversa pendente (inspeção STEP parcial existente); 10 fabricação pendente; 11 integrações pendentes; 12 aprendizado pendente; 13 CERBERUS/estresse pendente (regressão local feita); 14 PTSA pendente; 15 instalador Windows pendente; 16 publicação e validação final pendentes.
Estrutura local pronta para criação manual de HEFESTO-Engenharia-Generativa: index raiz, README, assets, hefesto, docs, tests, tools, evidências, .gitignore e workflow de CI Linux/Windows proposto (não executado no GitHub). Documentos docs/09_RODADA_06_VALIDACAO.md e docs/10_STATUS_E_PUBLICACAO.md. Somente esta ficha está publicada; nenhuma criação de repositório próprio nem envio de código-fonte nesta rodada.
