# ÍRIS — Motor de Segmentação e Atenção Visual

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/59%20-%20%C3%8DRIS/D59-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20%C3%8DRIS.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [59 - ÍRIS](imagens-dos-programas/59%20-%20%C3%8DRIS/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (olho tecnológico segmentado) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.


**Idealização e direção:** Douglas Corrêa Cavasso  
**Revisão:** 17/12/2026 · **Versão candidata local:** 0.4.0  
**Prioridade:** Altíssima — dependência transversal da trilha OTA/OCROTA/VOTRA.  
**Repositório independente pretendido:** `douglascorreacavasso/IRIS-Motor-de-Segmentacao-e-Atencao-Visual`. Consultas diretas por IRIS e pelo nome completo retornaram 404; a conexão GitHub disponível não oferece criação de repositórios. Esta ficha não afirma publicação do aplicativo. A autorização atual de publicação substitui a restrição histórica de desenvolvimento local.

## 1. Objetivo e fronteiras
Motor independente, compartilhável, que recebe imagens RGB, vídeos e prompts de seleção; devolve regiões, máscaras binárias, recortes, contornos, IDs temporários, mapa de contraste, métricas e evidências. Futuramente: atenção orientada à tarefa, oclusão, segmentação por conceitos, profundidade fornecida por outros motores e aprendizagem revisada. Não confundir segmentação com reconhecimento semântico, reconhecimento de identidade pessoal, reconstrução geométrica ou distância métrica. Não acionar robôs nem capturar mídia sem autorização.

OTA observa o mundo digital, OCROTA reconstrói e analisa geometria óptica, VOTRA observa o ambiente físico, ÍRIS fornece seleção e máscaras. A decisão original ADR-001 previa hospedar o módulo no OTA; a decisão de produto atual é pacote `iris` independente e adaptadores opcionais, sem substituir os motores existentes.

## 2. Arquitetura e fluxo
```mermaid
flowchart TD
 A[Entrada autorizada: imagem, vídeo, prompts] --> B[Decodificação e validação]
 B --> C{Motor explicitamente selecionado}
 C --> D[OpenCV CPU]
 C --> E[SAM 2.1 opcional]
 D --> F[Máscaras e regiões]
 E --> F
 F --> G[Refinamento e evidências]
 G --> H[Comparação com referência]
 H --> I[Revisão humana]
 I --> J[Exportação e memória]
 J --> K[SDK local e adaptadores]
 K --> L[OTA / OCROTA / VOTRA / consumidores]
 I -. Correção revisada futura .-> C
```

Módulos propostos: ÍRIS-SEG (segmentação), TRACK (vídeo), FOCUS (atenção), EDGE (bordas/matting), DEPTH (interface com mapas externos), MEMORY (sessões), RECALL (similaridade), SEMANTIC (conceitos), LEARN (aprendizado supervisionado), VALIDATOR (métricas e evidências). A nomenclatura é arquitetural, não prova que os dez módulos estejam completos.
Arquivos presentes no pacote: `iris/core.py`, `io.py`, `sam.py`, `runtime.py`, `video.py`, `cli.py`, `app.py`, `studio.py`, `perception_sdk.py`; `studio/` interface local; `assets/` SVG/PNG/ICO; `documentos/` arquitetura, pesquisa, validação, fluxograma e SDK; `tests/`, `evidencias/`, `scripts/`. Preserva as versões anteriores. Sem pesos de terceiros ou dados privados.

## 3. Identidade e interface
Ícone ÍRIS original em SVG, PNG e ICO multirresolução; paleta original preservada: fundo #090e1a, painel #111a2b/#151f33, texto #e9edf8, ciano #65e9df, violeta #a78bfa, azul #6fa8ff, alerta #f1bd76. Workspace próprio com navegação à esquerda, original/resultado lado a lado, inspetor de motores e camadas, indicadores, log e exportação. Mimetismo estrutural de CVAT, X-AnyLabeling e napari; não é fork nem contém código copiado dessas interfaces. 25 bancadas navegáveis e capturas históricas do protótipo 0.3, renderizadas pelo frontend real com fixture sintética. Não afirmar nova captura de 0.4.

| Nº | Bancada | Estado atual |
|---:|---|---|
|1|Central de percepção|CPU, sessão e regiões|
|2|Mesa de imagens|Otsu, GrabCut, prompts; SAM opcional não homologado|
|3|Mesa de vídeos|Prévia de até 24 quadros, API 48; fluxo óptico experimental|
|4|Mesa de câmeras|Planejada|
|5|Mesa de atenção|Contraste local, não semântico|
|6|Mesa de contornos|Contorno binário|
|7|Mesa de máscaras|Máscara binária|
|8|Mesa de oclusões|Planejada|
|9|Mesa de transparências|Alfa binário, matting suave pendente|
|10|Mesa de profundidade|Planejada|
|11|Mesa de movimento|Diferença de dois quadros|
|12|Mesa de iluminação|CLAHE|
|13|Segmentação hierárquica|Planejada|
|14|Reconhecimento visual|Planejada|
|15|Segmentação textual|Planejada|
|16|Mesa comparativa|Otsu / GrabCut|
|17|Mesa de treinamento|Planejada|
|18|Processamento em lote|Até 20 imagens, relatório por item|
|19|Banco de experiências|Histórico local de até 100 operações, sem imagens|
|20|Memória visual|Planejada|
|21|Laboratório de mimetismo|Refinamento morfológico|
|22|Laboratório de validação|IoU e Dice contra referência|
|23|Central de integrações|SDK separado disponível localmente; ligação gráfica pendente|
|24|Monitor de desempenho|Latência CPU|
|25|Modo aula|Demonstração por caixa e pontos|

## 4. Base tecnológica e estratégia de reaproveitamento
| Tecnologia | Uso | Situação |
|---|---|---|
|[OpenCV](https://github.com/opencv/opencv), NumPy, Pillow|Otsu, GrabCut, Farneback, CLAHE, imagens|Executados localmente|
|[SAM 2](https://github.com/facebookresearch/sam2)|Segmentação por prompts e vídeo|Adaptador escrito; pesos e CUDA não testados|
|[CVAT](https://github.com/cvat-ai/cvat), [X-AnyLabeling](https://github.com/CVHub520/X-AnyLabeling), [napari](https://github.com/napari/napari)|Referência funcional e anotação|Referência de interface, sem fork|
|[Grounding DINO](https://github.com/IDEA-Research/GroundingDINO), [Grounded SAM 2](https://github.com/IDEA-Research/Grounded-SAM-2), [SAM 3](https://github.com/facebookresearch/sam3)|Segmentação por texto/conceitos|Candidatos; licença e pesos a revisar|
|[Cutie](https://github.com/hkchengrex/Cutie), [XMem](https://github.com/hkchengrex/XMem), [CoTracker](https://github.com/facebookresearch/co-tracker)|Rastreamento, memória, oclusão|Candidatos|
|[DINOv2](https://github.com/facebookresearch/dinov2)|Descritores e recuperação de referências|Candidato|
|[PyMatting](https://github.com/pymatting/pymatting), [ViTMatte](https://github.com/hustvl/ViTMatte)|Alfa contínuo|Candidatos|
|[scikit-image](https://github.com/scikit-image/scikit-image), [Datumaro](https://github.com/open-edge-platform/datumaro)|Refinamento, interoperabilidade de anotações|Candidatos|
|[ONNX Runtime](https://github.com/microsoft/onnxruntime), OpenVINO, TensorRT|Otimização após testes de equivalência|Candidatos|

Referências externas: [CVAT Workspace](https://docs.cvat.ai/docs/annotation/annotation-editor/main-screen/), [ilastik](https://www.ilastik.org/documentation/), [Fiji/ImageJ](https://imagej.net/imaging/segmentation), [GIMP](https://docs.gimp.org/3.0/en/gimp-tool-foreground-select.html), [3D Slicer](https://slicer.org/), [DAVIS](https://davischallenge.org/), [PyMatting](https://pymatting.github.io/). A seleção deriva do levantamento anterior; não equivale a auditoria atual de todas as licenças. Revisar código, pesos, dados, licenças transitivas e SBOM antes da redistribuição; a licença do código próprio aguarda decisão do autor. Começar com SAM Tiny/Small, um modelo residente e lotes limitados; alvo 12 GB VRAM e 32 GB RAM, não garantia de desempenho.

## 5. SDK local V0.4.0 — implementação desta rodada
Envelope `perception.rpc.v1`; motor `iris`; HTTP POST `127.0.0.1:18744/v1/invoke`. Separado do Studio (8765). Token Bearer aleatório de sessão por variável `PERCEPTION_API_TOKEN`. API desligada até execução explícita, sem proxy/redirecionamento, Host restrito, Origin recusado, sem logs de conteúdo. JSON até 4 MiB ida/volta, PNG até 1.048.576 pixels, até 8 regiões, 64 pontos por classe. Sem arquivos arbitrários, downloads, execução de código, câmera ou GPU via RPC.

| Operação | Entrada | Saída |
|---|---|---|
|`capabilities`|{}|Motor, operações e limites|
|`segment.cpu`|image_png, caixa e pontos opcionais, min_area/max_regions|iris.rpc-region-set/1 com bbox xyxy, máscara binária PNG base64, área, ID local e hash RGB|
|`attention.contrast`|image_png|iris.attention/1, PNG monocromático de contraste local|
|`mask.compare`|candidate_mask_png e reference_mask_png|iris.mask-metrics/1, IoU e Dice|

SDK embutido: `iris.perception_sdk.invoke`; cliente HTTP: `iris.perception_sdk.call`. Máscaras RPC têm contrato distinto de `iris.region-set/1` em disco (arquivos relativos), evitando quebra de compatibilidade. IDs não equivalem a identidade real; coordenadas são do PNG original. SAM não habilitado via RPC nesta versão. A comunicação foi exercitada por cliente e servidor reais no mesmo ambiente local, não apenas mock. Nenhum consumidor foi alterado.

## 6. Consumidores e objetivos
| Consumidor | Uso previsto |
|---|---|
|OTA|Máscaras de interfaces, componentes e atenção digital|
|OCROTA|Silhuetas, contornos, separação de partes e refinamento de mimetismo|
|VOTRA|Máscaras de objetos, vídeo, rastreamento, regiões de interesse para profundidade calibrada|
|CIS / FOTON|Separação de elementos e recortes de edição|
|ORIGAMI / MIMESIS / SCAN3D|Silhuetas e evidências para reconstrução|
|PLAYER / Studio Games / XODÓ / ÂNIMA|Regiões de referência, partes e movimentos|
|PRÁXIS / ROBOFICINA|Regiões observadas e evidências, sem comando físico|
|CAIN / CAIN Autotelic|Atenção, padrões e referências|
|MRC / MNEMOS|Correções revisadas e memória, sem compartilhar dados brutos automaticamente|
|MARKETRON / VA / Pesquisador de Marketing|Separar produtos e elementos visuais autorizados|
|New-API / RIP Studio / Arquiteto Infinity|Integração RPC optativa, preservar fallback local|
|CERBERUS / ARGOS|Validação, regressão e evidências|

Integrações ainda não executadas nos consumidores. A separação de contrato permite adoção progressiva e versionada; não converter disponibilidade de API em prova de integração.

## 7. Execução
Requer Python 3.10+ (CI proposta 3.11), Tk para aplicação desktop anterior. Instalar dependências em ambiente virtual: `python -m pip install -r requirements.txt`; executar `python -m iris.studio` ou `python -m iris.app`; CLI `python -m iris.cli evidencias/entrada_sintetica.png meu_resultado`. Saída nova, sem sobrescrita. Windows: BATs de desenvolvimento existentes; não são instalador EXE/MSI. Para API PowerShell: `$env:PERCEPTION_API_TOKEN = python -c "import secrets; print(secrets.token_urlsafe(32))"`; `python -m iris.perception_sdk`. Instalar SAM oficial em ambiente separado, configurar checkpoint local confiável, variante e dispositivo; não baixar ou executar pesos desconhecidos. Erros explícitos, sem fallback neural silencioso.

## 8. Evidências e limites
- Base recuperada V0.3.0: SHA-256 `0b9a3355d2f5a0d9460c997c2e9bdf2a9cb98b7b93c4822ea9c95b8651d3521c`; 45/45 pytest reexecutados.
- V0.4.0: 57/57 pytest executados em Linux CPU (45 anteriores + 12 novos). Segmentação automática/caixa, atenção, comparação, campos inválidos, máscara inválida e HTTP real, token/origem/operação rejeitados. Evidência no pacote `evidencias/testes_v04.txt`. Receita de CI Windows/Linux incluída, ainda não executada no GitHub.
- ZIP candidato `IRIS_v0.4.0_publicacao_candidata.zip`, SHA-256 `9fcb9068179bff189870117930b19ebcbb96183a9568c559c341a28a8756c8dc`; inclui código, ícone, 25 capturas históricas, pesquisa, fluxograma e testes. Não é asset publicado.
- Não houve inferência SAM com pesos reais, teste CUDA, benchmark fotográfico independente, sensores reais, homologação Windows ou execução dos consumidores. Não publicar esses resultados como validação completa.
- Riscos: fundos complexos, oclusões e deformações, reflexos, transparências, iluminação, caixa/semântica ambígua, falta de pesos, OOM, codecs, limites de RAM/VRAM e desempenho. Memória local do navegador não é aprendizado neural. Não usar máscara como prova de espaço livre, distância ou identidade.

## 9. Rodadas seguintes e critérios de aceite
1. R05: publicação do repositório próprio, CI real Linux/Windows, revisão de licenças e integridade; não reconstruir V0.4.
2. R06: SAM 2.1 Tiny/Small com pesos oficiais, teste real imagem e prompts, CPU/GPU e limites; medir qualidade versus baseline.
3. R07: segmentação neural temporal, oclusão/perda/reentrada, vídeo multiobjeto, benchmark DAVIS/LVOS, comparação com Cutie e CoTracker.
4. R08: contornos, matting e profundidade fornecida com calibração, atenção orientada à tarefa, separação de conceitos.
5. R09: memória SQLite de experiências revisadas, descritores, treino versionado com holdout por cena/seqüência, rejeição de regressão e rollback.
6. R10: adaptadores reais OTA/OCROTA/VOTRA e New-API, expansão aos consumidores, regressão sem substituir motores anteriores.
7. R11: workers limitados, cancelamento, CPU/GPU, p50/p95, throughput, RAM/VRAM, datasets independentes e métricas por categoria.
8. R12: instalador único Windows EXE/MSI com ícone, instalação limpa, atualização, preservação de dados, rollback, desinstalação e capturas reais; releases apenas após homologação.

Metas propostas a calibrar: IoU mediana >=0,85 no conjunto simples, J&F >=0,75 em referência temporal, zero quebra de contratos/overwrite e regressão avaliada por condição. Teste cego separado por cena/vídeo. Registrar fonte/licença, seed, commit, ambiente, entradas, saídas, hashes, falhas, correções e evidência conforme [Protocolo Universal](PROTOCOLO.md) e [PTSA](PTSA_PROTOCOLO_V1.0.md). Numeração definitiva e Word mestre a consolidar, não alterar o acervo anterior.

**Conclusão:** documentação técnica corrente; desenvolvimento V0.4.0 local comprovado. Repositório de software próprio e sua publicação permanecem pendentes por falta de operação de criação na conexão. Não houve alteração de OTA/OCROTA/VOTRA nesta rodada.


## 10. Continuidade V0.5.0 — 17/12/2026
Pacote candidato local `IRIS_v0.5.0_candidato.zip` (26.263.664 bytes, SHA-256 `1098216225206608cd402517ca0317ca7e7708513120278e765cdc87d2bddf11`). Base V0.4 preservada. Novo código não publicado no repositório independente: consulta direta por IRIS e IRIS-Motor-de-Segmentacao-e-Atencao-Visual novamente 404; ferramenta de criação de repositórios não disponível na conexão.

Implementações e validações locais:
- Associação temporal de máscaras observadas por OpenCV, IoU e margem de melhor correspondência mútua, perda explícita de ID sem reidentificação, prévia de clipes; motor anterior preservado. Mesa de oclusões informa perda, não prova oclusão.
- Hierarquia geométrica por contenção de máscaras importadas; estatísticas de mapas externos PNG 8/16 bits por máscara, escala métrica somente declarada, sem calibração verificada.
- Memória de referências revisadas SQLite com 55 descritores LAB/Hu, hash, deduplicação, rejeição de conflito, persistência e consulta; sem treino neural ou upload.
- Central gráfica de integração local: inicia/para API real em 127.0.0.1:18744, token aleatório de sessão, exportação de contrato sem credencial. SDK anterior preservado. Studio de usuário único, não expor à rede.
- Receita de instalador único EXE via PyInstaller/Inno Setup e workflow Windows de instalação, reinstalação da mesma versão, execução e desinstalação; ainda não executado. Smoke da fonte Linux CPU/Tk/Xvfb e RPC aprovado. Nenhum binário Windows produzido.
- Receita de smoke SAM 2.1 real, opcional e manual, código oficial fixado em `2b90b9f5ceec907a1c18123530e92e794ad901a4` e pesos Tiny oficiais; ainda não executada, sem SAM2 instalado ou CUDA disponível no ambiente local.

Evidências: baseline 57/57 testes, candidato 76/76 (19 novos); 100 cenas sintéticas simples com 200 máscaras, retenção dos dois IDs 100/100 e perda de um ID 100/100, IoU 1,0 nesse cenário simplificado. Não representa benchmark real. 25 abas navegadas e 27 capturas do frontend real Chromium com ponte Python para servidor HTTP real (navegação loopback direta bloqueada); zero erros JS observados. Fluxos de salvar/consultar referência e iniciar/parar API exercitados. 18 bancadas CPU básicas, 3 ferramentas locais, 4 estruturas pendentes. Relatório detalhado em `documentos/RODADA_V05.md` e evidências no pacote local. Não afirmar 100% funcional.

Bloqueadores restantes: criação/publicação do repositório, execução CI Windows e SAM, câmera física, reconhecimento especializado, segmentação textual por conceitos, treino neural, matting, vídeo neural, integração efetiva dos consumidores, corpus independente, GPU/RAM/VRAM, instalação/atualização entre versões/rollback e licenças. Nenhuma alteração nos consumidores nesta rodada.


## V0.6.0 — alfa contínuo experimental
Baseline 76/76; candidato 81/81 testes locais. Módulo iris.matting com trimap 0/128/255, interpolação geométrica OpenCV, RGBA e adaptador opcional PyMatting não executado. Limite 1 MP. Não comprova transparência física. SAM2 indisponível localmente; interface, consumidores e instalador não alterados. ZIP candidato SHA256 d2ff4f81d86a871e24481c720dbcb43612c720631261d73365cdc1acbfbe1c66. Homologação pendente.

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
