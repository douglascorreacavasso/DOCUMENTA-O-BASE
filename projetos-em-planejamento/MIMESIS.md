# MIMESIS Studio — Motor de Reconstrução Visual e Geométrica

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="../imagens-dos-programas/INV83%20-%20MIMESIS/INV83-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20MIMESIS.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV83 - MIMESIS](../imagens-dos-programas/INV83%20-%20MIMESIS/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (esfera dividida entre aparência e malha com órbita de observação) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.

**Idealização e direção:** Douglas Corrêa Cavasso. **Revisão:** 17/12/2026. **Estado:** 0.6.0-alpha local, candidato não publicado em repositório próprio, sem homologação final. Nome reservado: `MIMESIS-Reconstrucao-Visual`. Busca e consulta direta não localizaram o repositório (404); o conector não dispõe de criação de repositórios. Não se conclui que o bloqueio da conta continue vigente.

## Objetivo e diferenciação
Transformar referências fotográficas, vídeos, silhuetas, profundidade calibrada e malhas existentes em candidatos de geometria, superfícies e materiais utilizáveis. Separar evidência observada de hipótese: uma foto não determina escala física, verso ou material verdadeiro. Motor compartilhável independente com interface desktop local; Windows x64 como alvo, CPU e GPU futura (perfis para 12 GB VRAM e 32 GB RAM); Linux como ambiente experimental.
OTA: percepção; CIS: tratamento fotográfico; ÍRIS: máscaras; OCROTA: profundidade/superfícies observadas; VOTRA/SCAN3D: aquisição e calibração. MIMESIS reutiliza PLY e dados RGB-D, sem duplicar o OCROTA. MRC/MNEMOS: comparação e memória; CERBERUS: validação futura. Beneficiários: PLAYER, Studio Games, XODÓ, ORIGAMI, Mesa3D, ROBOFICINA, HEFESTO, MATERIA e ÂNIMA. Integração ponta a ponta com esses programas ainda não demonstrada.

## Identidade, interface e 30 especialidades
Ícone próprio: esfera dividida entre aparência e malha com órbita de observação; formatos SVG/PNG/ICO no pacote local. Paleta #0A1120, #121F33, #192C43, #4EE1D5 (ciano), #A994FF (violeta), #E4EEFB, #A3B5CA, #FFCB80 e #8BE6B3. Mimetismo funcional da organização Meshroom (galeria, visualizador, inspetor e grafo); interface Tkinter de código próprio, não fork. Dez abas navegáveis agrupam as especialidades planejadas:

| Aba | Especialidades |
|---|---|
| Projetos | Central de projetos, memória visual e geométrica |
| Referências | Importação visual |
| Reconstrução | Fotogrametria, monocular, 360°, ambientes, mimetismo geométrico, profundidade, nuvens de pontos, simetria, partes ocultas, personagens, objetos mecânicos |
| Malhas | Laboratório de malhas, retopologia, correção geométrica |
| Materiais | Materiais, texturas, iluminação, reflexos |
| Comparação | Mimetismo fotográfico, comparação tridimensional |
| Fluxo | Navegação e refinamento recursivo |
| Motores | Laboratório de aprendizado, integração entre programas |
| Exportação | Otimização para jogos, preparação para impressão 3D, exportação universal |
| Modo aula | Modo aula, diagnóstico e homologação |

Janela adicional de fotogrametria esparsa; comando RGB-D novo na aba Reconstrução. Interface com painéis opacos, mínimo 1400×860; transparência real, DPI Windows, cancelamento e acessibilidade pendentes. A presença da aba não comprova execução integral das ferramentas futuras.

## Fluxograma arquitetural
```mermaid
flowchart TD
 A[Imagens / vídeo / RGB-D / PLY] --> B[CIS / OTA / ÍRIS]
 B --> C[Calibração / OCROTA / VOTRA / SCAN3D]
 A --> D[Reutilizar malha observada]
 C --> E[Fotogrametria / silhuetas / fusão]
 E --> F[Geometria candidata]
 D --> F
 F --> G[Superfícies / UV / materiais / iluminação]
 G --> H[Render e comparação]
 H --> I{Portões de qualidade}
 I -- Reprovado --> F
 I -- Aprovado --> J[LOD / exportação]
 J --> K[PLAYER / Studio Games / XODÓ / outros]
 H --> L[MRC / MNEMOS]
 L --> F
```
Grafo de navegação atual, não executor nodal automático. Preservar fontes, hashes, calibração, unidades, eixos, máscaras e incerteza. Fusão 0.4 usa câmera X direita/Y baixo/Z frente e transformação rígida camera_to_world; superfície legada usa X direita/Y cima/-Z frente; conversão explícita necessária.

## Pesquisa tecnológica: 34 repositórios candidatos
| Grupo | Projetos |
|---|---|
| Base | [Meshroom](https://github.com/alicevision/Meshroom), [AliceVision](https://github.com/alicevision/AliceVision), [COLMAP](https://github.com/colmap/colmap), [OpenMVG](https://github.com/openMVG/openMVG), [OpenMVS](https://github.com/cdcseacave/openMVS), [MicMac](https://github.com/micmacIGN/micmac) |
| Aquisição e percepção | [OpenCV](https://github.com/opencv/opencv), [FFmpeg](https://github.com/FFmpeg/FFmpeg), [SAM 2](https://github.com/facebookresearch/sam2), [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2), [VGGT](https://github.com/facebookresearch/vggt), [DUSt3R](https://github.com/naver/dust3r), [MASt3R](https://github.com/naver/mast3r), [TRELLIS](https://github.com/microsoft/TRELLIS) |
| Fusão e malhas | [Open3D](https://github.com/isl-org/Open3D), [MeshLab](https://github.com/cnr-isti-vclab/meshlab), [PyMeshLab](https://github.com/cnr-isti-vclab/PyMeshLab), [CloudCompare](https://github.com/CloudCompare/CloudCompare), [CGAL](https://github.com/CGAL/cgal), [Trimesh](https://github.com/mikedh/trimesh) |
| Render inverso e materiais | [NVDiffRec](https://github.com/NVlabs/nvdiffrec), [NVDiffRecMC](https://github.com/NVlabs/nvdiffrecmc), [nvdiffrast](https://github.com/NVlabs/nvdiffrast), [Nerfstudio](https://github.com/nerfstudio-project/nerfstudio), [gsplat](https://github.com/nerfstudio-project/gsplat), [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX), [MVS-Texturing](https://github.com/nmoehrle/mvs-texturing) |
| Otimização e intercâmbio | [xatlas](https://github.com/jpcy/xatlas), [meshoptimizer](https://github.com/zeux/meshoptimizer), [OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD), [glTF Validator](https://github.com/KhronosGroup/glTF-Validator), [KTX-Software](https://github.com/KhronosGroup/KTX-Software), [Blender](https://github.com/blender/blender), [Instant Meshes](https://github.com/wjakob/instant-meshes) |

Fontes externas: [Meshroom](https://meshroom.org/), [COLMAP](https://colmap.github.io/), [CloudCompare](https://cloudcompare.org/), [MeshLab](https://www.meshlab.net/), [Blender](https://www.blender.org/), [G'MIC](https://gmic.eu/), [CGAL](https://www.cgal.org/), [MaterialX](https://materialx.org/), [glTF](https://www.khronos.org/gltf/), [OpenUSD](https://openusd.org/), [Poly Haven](https://polyhaven.com/), [ETH3D](https://www.eth3d.net/), [DTU](https://roboimagedata.compute.dtu.dk/), [Middlebury](https://vision.middlebury.edu/stereo/), [NVIDIA Research](https://research.nvidia.com/). Referências comerciais: RealityScan, Agisoft Metashape, 3DF Zephyr e Substance 3D Sampler, sem incorporação de código proprietário.

Combinações propostas: AliceVision/COLMAP/OpenMVG para poses; Open3D/OpenMVS para densificação; VGGT/MASt3R para hipóteses; NVDiffRec/NVDiffRecMC/MaterialX/OpenPBR para materiais; CGAL/PyMeshLab para reparos; xatlas/Blender para UV; meshoptimizer/KTX para otimização; CloudCompare/ETH3D/DTU para verificação. Interface única e adaptadores independentes. Auditar licenças por versão de código, pesos, datasets e binários; MPL, GPL/AGPL, NVIDIA e restrições não comerciais não são intercambiáveis. Nenhuma fusão integral alegada.

## Evolução e evidências
| Versão | Entrega |
|---|---|
| 0.1 | Superfície RGB-D, volume por silhuetas calibradas, importação PLY e exportação GLB/OBJ/PLY. IoU sintética 2/4/8/16 vistas: 78,65/90,35/96,75/98,00%; 16 testes reportados. |
| 0.2 | Dez abas, FFmpeg, limpeza reversível, comparativo, catálogo de motores; 18 testes reportados. |
| 0.3 | OpenCV SIFT, triangulação esparsa, pose estimada ou calibração declarada, SciPy, adaptadores candidatos COLMAP/Meshroom. Middlebury Motorcycle: 894 correspondências, 862 pontos, 810 avaliados, MAE 0,654 px, mediana reprojeção 0,059 px, 96,54% até 2 px nos pontos avaliados. Não equivale a fidelidade de malha. Baseline 28/28 testes reexecutados em Linux. |
| 0.4 | Fusão RGB-D métrica por voxels com poses fornecidas, média por vista, suporte mínimo, máscara 127 excluída, PLY + NPY de suporte + manifesto SHA-256. 35/35 testes; 10 abas reabertas e capturadas. Plano sintético: 3 vistas, 57.600 amostras, 6.000 voxels antes do filtro, 4.800 pontos com suporte mínimo de 2 vistas. Não é TSDF nem malha; teste RGB-D real e interação completa do novo botão pendentes. |

COLMAP, Meshroom/AliceVision e Open3D indisponíveis no ambiente; não instalados nem executados. Adaptador COLMAP testado com stub, não homologado. Materiais auxiliares heurísticos, sem PBR medido; sem GPU/Windows/instalador homologado. Capturas e logs no pacote local, não anexados aqui.

## Estrutura e execução
`src/studio.py` (interface), `src/app.py` (legado), `src/motor.py` (geometria), `src/photogrammetry.py`, `src/external_engines.py`, `src/photo_ui.py`, `src/rgbd_fusion.py`, `testes/`, `documentos/`, `evidencias/`, `assets/`, `distribuicao/`, `index.html`, `README.md`, `requirements.txt`.
Python/Tk, NumPy, OpenCV, SciPy, Trimesh, scikit-image, Pillow; FFmpeg opcional. Instalar dependências com `python -m pip install -r requirements.txt`; executar `python src/studio.py`; regressão `python -m unittest discover -s testes -v`. Fusão: `python src/rgbd_fusion.py evidencias/rgbd/entradas/config.json --out trabalhos/fusao`. JSON: units=m, views (rgb, depth NPY, K 3×3, camera_to_world 4×4, mask opcional), voxel_m, min_views, step. Saída nova; hashes no momento de exportar, sem garantia de imutabilidade durante leitura. Suporte conta entradas declaradas, não independência estatística. Limites de pixels/amostras.

## Roteiro e homologação
1. Homologar COLMAP/AliceVision reais com conjunto multivista e reimportação.
2. RGB-D real com calibração, sobreposição, precisão métrica, outliers; TSDF/Open3D com tratamento de regiões desconhecidas.
3. Superfícies 360°, fechamento apenas justificado ou rotulado como hipótese; preservar observação original.
4. UV, render inverso, PBR e iluminação; testar em vistas/iluminações independentes.
5. Retopologia, LOD, glTF/USD/MaterialX; N1–N10 por fidelidade, custo e aplicação, não apenas polígonos.
6. Persistência, cancelamento, checkpoints, memória comparativa e interoperabilidade com consumidores.
7. Windows x64/GPU, RAM/VRAM, estresse, instalador único com atualização/reparo/rollback, index de vitrine, histórico, capturas reais e releases após aprovação.
Métricas: IoU, Chamfer, cobertura, reprojeção, SSIM/PSNR/LPIPS quando adequados, erro dimensional, faces degeneradas, auto-interseções, reimportação, tempo e recursos. Aplicar [Protocolo Universal](../PROTOCOLO.md) e [PTSA](../PTSA_PROTOCOLO_V1.0.md): baseline, reprodução, correção, regressão, auditoria e rollback. Versão 0.3 preservada. Registro central aditivo sem número definitivo até conciliar inventário. Word mestre, código, instalador, capturas e repositório próprio pendentes; nenhuma publicação do programa é alegada.

## Evolução 0.5.0-alpha — 17/12/2026
Candidato local, código ainda não publicado. Baseline 0.4 reexecutada: 35/35 testes. Novo motor CPU TSDF projetivo de banda estreita (NumPy/scikit-image/Trimesh): RGB-D calibrado, poses rígidas, rejeição de máscaras desconhecidas e descontinuidades, suporte por vista, marching cubes com descarte conservador de faces em células sem suporte. Exporta PLY/OBJ/GLB, NPY de suporte e manifesto. Novo motor de avaliação SciPy cKDTree: amostragem por área, distâncias bidirecionais aproximadas, tolerância declarada, sem alinhamento automático. Dois comandos na interface, dez abas e ícone preservados. 45/45 testes automatizados Linux; dez abas capturadas e dois botões acionados com seletores/diálogos simulados, processamento e exportação reais.

| Experimento sintético | Resultado |
|---|---|
| Plano, 3 vistas | 2.460 vértices, 4.720 faces, 4.880 descartadas por falta de suporte, zero degeneradas, malha aberta |
| Esfera, raio 0,4 m, 1/4/8/10 vistas | 2.964/7.470/12.000/14.848 faces, todas abertas |
| Esfera, 10 vistas, voxel 20 mm | Erro radial médio 0,601 mm nos vértices; P95 2,163 mm |
| Comparação com icosfera de referência | 50 mil amostras por malha, média simétrica 3,316 mm; 100% das amostras em ambas direções dentro de 20 mm |

A esfera usa profundidades analíticas sem ruído e poses conhecidas; não comprova precisão de scanner, malha fechada nem reconstrução real 360°. Distâncias amostradas não são distâncias exatas ponto-triângulo; a contagem de faces não mede fidelidade. Erro radial aumentou com mais vistas. Open3D, COLMAP e Meshroom/AliceVision reais indisponíveis. Persistem: RGB-D real, fotogrametria densa, PBR/NVDiffRec/MaterialX, UV/retopologia/LOD, persistência, cancelamento, integração ponta a ponta, GPU/Windows e instalador. Regressão não equivale a homologação integral. Relatório e código da 0.5, capturas e evidências estão no pacote local; rollback pelo ZIP 0.4. A criação do repositório próprio continua indisponível pelo conector; busca não localizou MIMESIS nesta revisão.

## Evolução 0.6.0-alpha — rodada 1/5
17/12/2026. Baseline 0.5: 45/45 testes reexecutados; regressão 0.6: 54/54 (9 novos). Candidato CPU/Linux, não homologado.
- COLMAP: novo adaptador SfM → MVS → Poisson → GLB, métricas esparsas, logs e SHA-256. Binário ausente; somente tratamento de ausência testado. Sem métricas COLMAP reais nem Chamfer contra referência alinhada. Instalação Windows CUDA: releases oficiais, selecionar colmap.exe e executar src/dense_colmap.py. [Staging parcial de código](MIMESIS-0.6/README.md).
- Experimento real alternativo: Middlebury 2014 Motorcycle via scikit-image, OpenCV SGBM + consistência esquerda-direita. 265.072 pixels de disparidade válidos, 249.197 em suporte comum, MAE 0,91274 px, 94,99% até 2 px, MAE de profundidade 43,90 mm. Distância média simétrica NN 11,342 mm em 62.300 pontos amostrados por nuvem no suporte comum; não é Chamfer de objeto completo. Reprojeção mediana esparsa 0,05879 px; densa não medida. Superfície aberta 66.243 vértices/125.707 faces, zero degeneradas; inclui fundo, sem verso.
- Open3D: adaptador Poisson, BPA, limpeza, ICP. Instalação indisponível; fallback SciPy limpeza real 862→826 pontos; ICP com translação artificial conhecida em nuvem real, não capturas independentes. Não há substituto equivalente de Poisson/BPA.
- meshoptimizer: adaptador não executado; fallback vertex clustering real com exportação GLB: LOD1 56.180 faces (-55,31%), LOD2 29.164 (-76,80%), LOD3 13.666 (-89,13%). Distâncias médias simétricas amostradas 11,135/11,196/11,522 mm; piso da métrica original contra si mesma 11,259 mm. Todos candidatos têm winding inconsistente, sem verificação de auto-interseções, não homologados; UV não preservado.
- PBR: baseColor projetado da foto esquerda, normal e roughness heurísticos, metalicidade zero assumida; GLB reimportado com mapas, sem separação de iluminação. Prévia CPU mostra geometria por cor de vértice, não shader PBR.
- Dez abas preservadas; capturas reais da reconstrução e materiais em Linux/Xvfb, processamento real e diálogo de pasta simulado. Pacote completo local SHA-256 374676733f5421954c6ff00a97da0dec23d2ec03553b3ee8d231a4ec80b95ec6. Código do adaptador COLMAP publicado no staging; ZIP completo, demais fontes e binários não publicados. Repositório próprio retorna 404.
- Próxima prioridade: MaterialX/NVDiffRec, UV e validação da reconstrução de materiais sob iluminação conhecida; corrigir topologia LOD e homologar binários externos, Windows/GPU e instalador. Fonte do dataset: https://vision.middlebury.edu/stereo/data/scenes2014/ (Scharstein et al., GCPR 2014).
