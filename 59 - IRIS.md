# 59 — ÍRIS Studio — Motor de Segmentação e Atenção Visual

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/59%20-%20%C3%8DRIS/D59-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20%C3%8DRIS.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [59 - ÍRIS](imagens-dos-programas/59%20-%20%C3%8DRIS/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (olho tecnológico segmentado) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.


**Idealização e direção: Douglas Corrêa Cavasso.** Registro de 17/12/2026. Prioridade altíssima. Versão candidata local V0.4.0, continuidade do ZIP V0.3.0. Repositório independente pretendido: `IRIS` (a consulta direta retornou 404 e a busca de repositórios instalados não retornou correspondência; criação ainda não disponível pelo conector). Não confundir ficha documental publicada com código publicado ou produto homologado.

## 1. Objetivo e escopo
Motor compartilhável de segmentação, atenção, acompanhamento e isolamento de regiões em imagens, vídeos e câmeras autorizadas. ÍRIS entrega máscaras, contornos, IDs temporais, relações geométricas e evidências a OTA (percepção espacial), OCROTA (mimetismo), VOTRA (profundidade), CIS (artefatos), CAIN/CAIN Autotelic (percepção), PLAYER/Studio Games (cenários), MIMESIS (reconstrução), ORIGAMI (silhuetas), XODÓ (partes), MRC (padrões), MNEMOS (memória) e CERBERUS (validação). Não substituir os motores existentes. Biblioteca independente com futura integração versionada ao OTA. Processamento local por padrão; sem captura automática, upload de mídia ou telemetria.

## 2. Identidade e interface
Nome ÍRIS Studio; slogan Perceber. Separar. Acompanhar. Ícone original de olho tecnológico segmentado, existente em SVG, PNG e ICO no pacote local. Paleta: violeta #A78BFA, azul #6FA8FF, ciano #65E9DF, fundo #090E1A, painéis #111A2B/#151F33, texto #E9EDF8, alerta #F1BD76. Mimetismo funcional de CVAT (workspace), X-AnyLabeling (prompts e modelos), napari (camadas), sem copiar marcas ou código de interfaces. Menu lateral, original/resultado, inspetor, regiões, parâmetros, seleção por caixa e pontos, logs e indicadores. Interface local em navegador, Tk e CLI anteriores preservados. Windows como alvo, Linux como ambiente de testes.

## 3. Bancadas
| Nº | Bancada | Estado candidato |
|---:|---|---|
| 01 | Central de percepção | Base CPU |
| 02 | Imagens | Base CPU; adaptador SAM não homologado |
| 03 | Vídeos | Prévia limitada, fluxo óptico experimental |
| 04 | Câmeras | Planejada |
| 05 | Atenção | Contraste local |
| 06 | Contornos | Base CPU |
| 07 | Máscaras | Base CPU |
| 08 | Oclusões | Planejada |
| 09 | Transparências | Alfa binário, não matting |
| 10 | Profundidade | Planejada |
| 11 | Movimento | Dois quadros |
| 12 | Iluminação | CLAHE |
| 13 | Segmentação hierárquica | Grafo de contenção geométrica candidato V0.4 |
| 14 | Reconhecimento visual | Planejado |
| 15 | Segmentação textual | Planejada |
| 16 | Comparativa | GrabCut/Otsu |
| 17 | Treinamento | Planejado |
| 18 | Lote | Até 20 imagens |
| 19 | Banco de experiências | Metadados locais, até 100 |
| 20 | Memória visual | Planejada |
| 21 | Mimetismo | Refinamento morfológico |
| 22 | Validação | IoU/Dice com referência |
| 23 | Integrações | Planejada |
| 24 | Desempenho | Latência CPU |
| 25 | Modo aula | Demonstração básica |

## 4. Fluxo e contratos
Entrada autorizada → decodificação RGB em pixels originais → roteador explícito OpenCV ou SAM → máscaras e contornos → atenção/rastreamento → relações de contenção → fusão de profundidade e memória (futuras) → validação → exportação PNG/RGBA/JSON → consumidores por SDK/API local. Contrato Region: máscara booleana H×W, object_id, engine, score opcional, área, bbox XYXY e visibilidade. Hierarquia: menor máscara-pai de área estritamente superior que contém pelo menos 95% da filha; raízes explícitas, sem ciclos, não equivale a partes semânticas. Limite 64 regiões no grafo. Preservar origem, versão, unidade e confiança de cada resultado. Sem fallback neural silencioso. Servidor apenas loopback; não expor na rede. Vídeo local até 20 MB, prévia padrão 24 quadros, até 48 pela API, 2,1 MP por quadro. Sem reidentificação comprovada.

## 5. Pesquisa e incorporação
Candidatos GitHub: [CVAT](https://github.com/cvat-ai/cvat), [X-AnyLabeling](https://github.com/CVHub520/X-AnyLabeling), [napari](https://github.com/napari/napari), [Labelme](https://github.com/wkentaro/labelme), [SAM 2.1](https://github.com/facebookresearch/sam2), [SAM 3](https://github.com/facebookresearch/sam3), [Grounded SAM 2](https://github.com/IDEA-Research/Grounded-SAM-2), [Grounding DINO](https://github.com/IDEA-Research/GroundingDINO), [Cutie](https://github.com/hkchengrex/Cutie), [XMem](https://github.com/hkchengrex/XMem), [CoTracker](https://github.com/facebookresearch/co-tracker), [DINOv2](https://github.com/facebookresearch/dinov2), [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2), [PyMatting](https://github.com/pymatting/pymatting), [ViTMatte](https://github.com/hustvl/ViTMatte), [micro-sam](https://github.com/computational-cell-analytics/micro-sam), [OpenCV](https://github.com/opencv/opencv), [scikit-image](https://github.com/scikit-image/scikit-image), [Datumaro](https://github.com/open-edge-platform/datumaro), [ONNX Runtime](https://github.com/microsoft/onnxruntime).
Fontes externas: [ilastik](https://www.ilastik.org/documentation/), [Fiji/ImageJ](https://imagej.net/imaging/segmentation), [GIMP](https://docs.gimp.org/3.0/en/gimp-tool-foreground-select.html), [3D Slicer](https://slicer.org/), [Meta SAM2](https://ai.meta.com/blog/segment-anything-2/), [Hugging Face](https://huggingface.co/), [Cutie](https://hkchengrex.com/Cutie/), [OpenCV](https://docs.opencv.org/), [OpenVINO](https://docs.openvino.ai/), [TensorRT](https://docs.nvidia.com/deeplearning/tensorrt/), [DAVIS](https://davischallenge.org/), LVOS e SA-V.
Estratégia: OpenCV já funcional; SAM 2.1 principal neural (tiny/small/base_plus/large), SAM 3/Grounding DINO para conceitos, Cutie/XMem para vídeo, CoTracker para pontos, DINOv2 para memória, PyMatting/ViTMatte para alfa contínuo, OTA/VOTRA para profundidade com escala explícita. ONNX/OpenVINO/TensorRT somente após comparação de equivalência. CVAT/ilastik para dados e correção humana. Candidatos não são integrações realizadas; revisar licença de código, pesos e datasets separadamente, fixar versões e hashes, SBOM, avisos e GPL/licenças próprias antes de distribuir. Sem incorporar código externo de interface nesta fase.

## 6. Evidência e validação
Regressão local reproduzida V0.3: 45/45 pytest. Candidato V0.4: 52/52 pytest, incluindo 7 testes novos de hierarquia; sintaxe JS verificada. Testes Linux CPU e fixtures sintéticas, não comprovação neural, Windows, GPU ou precisão real. Capturas de interface realizadas por Chromium com ponte de testes para Python; não equivalem a homologação ponta a ponta de distribuição. SAM 2.1 possui adaptador, mas pesos reais e CUDA ainda não validados. V0.4 não integra recuperação após oclusões, matting contínuo, memória ou profundidade. 12 mil casos planejados, não executados. Medir IoU, Dice, contornos, estabilidade temporal, perda/recuperação de IDs, latência, VRAM/RAM. Comparar baseline e candidato em conjuntos separados de treino/validação. Aplicar [Protocolo Universal](PROTOCOLO.md) e [PTSA](PTSA_PROTOCOLO_V1.0.md); registrar hipóteses e provas, regressões, revisão independente, checkpoints e rollback.

## 7. Distribuição e continuidade
Estrutura local: iris/ (núcleo, runtime, vídeo, hierarquia, IO, CLI, Tk, Studio), studio/ (HTML/CSS/JS), assets/, documentos/, evidencias/, tests/, scripts/, index.html. Código próprio sem licença de distribuição definida; pesos externos não incluídos. Preparar um instalador Windows único, detecção de instalação, atualização, backup e rollback; index de apresentação/download apenas quando release existir. Perfis GPU 12 GB/RAM 32 GB: começar com small, um modelo residente; testar VRAM e latência, sem promessas. Repositório independente e publicação do código ainda pendentes. Ordem: validar SAM real → matting e rastreamento multiobjeto/oclusão → câmera autorizada → profundidade e contratos OTA → conceitos e memória → treino → testes de estresse e instalador. Não declarar versão final antes de homologação.


## 8. Rodada incremental V0.5.0 — 17/12/2026
Base V0.4.0 preservada; candidato local V0.5.0. 52/52 regressão inicial e 80/80 testes finais Linux CPU. 25 bancadas navegadas via Chromium com ponte para processamento Python, zero erros JS; API HTTP testada separadamente. Corrigida falha de sobrescrita do cronômetro pelo trimap, teste acrescentado. Câmera: código de permissão explícita e captura manual, não validado fisicamente. Oclusões: associação conservadora entre dois quadros por cor, área e distância, rejeita ambiguidades; não prova oclusão ou reidentificação. Transparências: alfa contínuo aproximado por trimap 0/128/255, não matting neural. Profundidade: mapa relativo PNG cinza 8 bits importado, estatísticas por máscara, sem escala métrica. Reconhecimento: histogramas HSV com referência, não semântico. Treinamento: anotações rotuladas e exportadas com confirmação humana, nenhum treino. Memória visual: descritores HSV rotulados, até 100 entradas locais; API e abertura testadas, persistência real pendente. Integrações: contrato iris.regions/1 com RLE, SHA-256 e coordenadas XYXY, exportação e leitura comprovadas; sem conexão ativa com consumidores. Receita separada de build Windows Studio, não executada, sem instalador. Mantidos ícone e 25 bancadas. Pendentes: pesos SAM 2.1 reais, GPU, modelos externos, semântica textual, oclusões prolongadas, benchmarks reais, câmera física, integração OTA/OCROTA/VOTRA, revisão independente, Windows e instalador homologado. Busca de repositório independente IRIS novamente sem resultados; criação indisponível no conector, código não publicado. Não declarar V1.0.


## 9. Rodada 1/5 — V0.6.0 (17/12/2026)
Código-fonte publicado como candidato isolado no OTA, em `modulos/iris/`, branch `dev/iris-v0.6.0`, commit `a2bfe049d9244615f609181a19224dbeae1f79bc`, [PR #4 em rascunho](https://github.com/douglascorreacavasso/OTA/pull/4). 59 arquivos verificados pelos hashes Git dos blobs antes de criar o commit; nenhum arquivo ativo do OTA alterado e sem merge na main. O repositório independente IRIS continua indisponível para criação pelo conector. A pasta é a raiz a transportar ao repositório definitivo. Sem pesos neurais, sem instalador.

80/80 regressão inicial, 88/88 finais Linux/CPU (8 novos), sintaxe JS aprovada. Rastreador de recuperação por template NCC de escala fixa: máscara inicial GrabCut, limiar de similaridade 0,80, margem ao segundo candidato 0,08, estado perdido/expirado, retorno candidato; rejeita ambiguidades. Não confirma identidade, não suporta de modo robusto mudança de escala, rotação ou oclusão parcial. Mesa de vídeos permite escolher fluxo óptico anterior ou recuperação, caixa inicial XYXY, linha temporal, tempo por quadro e exportação da máscara.

Foto real: `skimage.data.coffee`, Rachel Michetti, CC0 (https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.coffee). GrabCut: 493,47 ms, IoU 0,88155 e Dice 0,93705 contra contorno manual aproximado, não benchmark oficial. Vídeo **controlado, simulado** a partir dessa foto: 24 quadros, 640×440, 10 fps, oclusão artificial nos índices 8–13, recuperação candidata no índice 14 (primeiro quadro novamente visível), 0 máscaras indevidas nos 6 quadros ocultos, IoU médio nos 18 quadros visíveis 0,91826 contra referência aproximada transladada; média 7,756 ms/quadro e mediana 7,3455 ms no update (exclui inicialização, decodificação e renderização). Não é filmagem nem oclusão natural validada. A tentativa de baixar vtest.avi falhou: curl (6) Could not resolve host: raw.githubusercontent.com. J&F oficial não calculado. Capturas de Studio executado via ponte Chromium/Python com foto e vídeo controlado, 0 erros JS no cenário focal; sem homologação HTTP ponta a ponta.

SAM 2.1 Tiny: curl (6) Could not resolve host: dl.fbaipublicfiles.com; pacote sam2 ausente; PyTorch 2.10.0+cpu, sem CUDA. Caminho padrão `models/sam2.1_hiera_tiny.pt` ao selecionar `IRIS_SAM_VARIANT=tiny`; `scripts/benchmark_sam.py` exporta máscara e latência por quadro com pesos reais, sem fallback. Não houve inferência neural nem métricas SAM. Grounding DINO não implementado. Próxima rodada: Cutie e PyMatting, com teste real e verificação de pesos/licenças; faltam vídeo filmado, oclusão natural, integração com consumidores e Windows/instalador.

Revisão visual posterior no mesmo PR: commit `0e9af15531e237f4c58d2c7091f22c24a159bd4a` corrige inicialização da Mesa de vídeos, rótulo do arquivo, motor exibido, contagem de regiões visíveis, marcações residuais e controles duplicados. 88/88 testes repetidos, captura focal refeita sem erros JS. O commit anterior é preservado no histórico.

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 70

1. Empacotar como plugin do Ateliê de Motores (contrato de entrada/saída, parâmetros, testes). Por quê: pedido direto: um programa de motores, não uma tela por motor
2. Publicar no GitHub o código que hoje está só no PC/DOCUMENTA-O-BASE. Por quê: o repositório está vazio
3. Criar o repositório no GitHub e publicar o código. Por quê: só existe a pasta no PC
4. Primeira tela e motor de segmentação
5. Integração com OTA/VOTRA. Por quê: consumidores da atenção visual

### Da análise da estrutura do código

1. **Média.** Tirar o ÍRIS de dentro do OTA. Por quê: O OTA está congelado; o motor não deveria depender dele.
