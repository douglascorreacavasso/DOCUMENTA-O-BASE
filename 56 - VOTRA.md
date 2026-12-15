# 56 — VOTRA — Visão Óptica Tridimensional em Robôs e Ambientes
**Idealização:** Douglas Corrêa Cavasso | **Versão oficial observada:** 0.4.0 | **Revisão:** 15/12/2026
[Repositório oficial](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes) · [commit inicial](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/a680225b9c6b4f1652512fe3d776392a6e52a9a5)

## 1. Objetivo e identidade
Percepção óptica do ambiente físico por webcam, câmera de robô, vídeo ou stream autorizado. Detectar objetos, estimar profundidade e posição, acompanhar movimento e relações espaciais. Não é capturador de tela. Independente do OCROTA (imagem/OCR espacial) e OTA (observação, relações e ações); reaproveita snapshots de motores de ambos, com origem e hashes em ORIGEM.md. O nome VOTRA deixa de ser proposta e passa a projeto numerado nº 56.

## 2. Arquitetura
| Módulo | Responsabilidade |
|---|---|
| votra/__main__.py | Captura OpenCV, CLI, janela local, exportação |
| votra/engine.py | DETR, detecção multiescala opcional, fusão de regiões, sobreposição |
| votra/visao3d.py | Depth Anything V2 monocular, apenas profundidade relativa |
| votra/ocrota_quality.py e ocrota_depth.py | Consistência de disparidade estéreo e profundidade métrica |
| votra/cena3d.py | Intrínsecos e projeção XYZ em eixos da câmera |
| votra/rastreio3d.py e grafo3d.py | Associação temporal e relações espaciais candidatas |
| semantica3d.py e pose3d.py | Motores preservados para futura integração |
| tests/test_engine.py | Testes sintéticos do contrato de percepção |
| index.html | Vitrine pública, não solicita câmera |

## 3. Fluxograma
```mermaid
flowchart TD
 A[Webcam / vídeo / stream autorizado] --> B[Captura OpenCV]
 B --> C[Quadro RGB e tempo]
 C --> D[DETR e detecção multiescala]
 C --> E{Modo de profundidade}
 E -- RGB --> F[Desconhecida]
 E -- Monocular --> G[Profundidade relativa]
 E -- Estéreo retificado --> H[Disparidade consistente + calibração]
 H --> I[Z métrico e projeção XYZ]
 F --> J[Associar região e confiança]
 G --> J
 I --> J
 D --> J
 J --> K[Rastreamento e relações]
 K --> L[Janela e sobreposição]
 K --> M[Exportação explícita: imagens, JSON, PLY métrico]
```

## 4. Contratos e limites
Entrada: quadro RGB; no estéreo, metades sincronizadas/retificadas, fx, fy, cx, cy, baseline real e offset. Saída: regiões bbox, classe pré-treinada, score, cobertura, profundidade relativa ou Z métrico candidato, posição XYZ, IDs temporários, velocidade quando aplicável e relações candidatas. Z óptico não equivale a distância radial ou tamanho de objeto. Sem escala monocular em metros. Profundidade candidata usa mediana da região central da caixa, cobertura mínima 60% e rejeição de dispersão superior a max(0,08 m, 15% da mediana). Não é máscara de instância. Proximidade não comprova contato; oclusão é hipótese. Não aciona robôs, não identifica pessoas biometricamente, não grava por padrão.

## 5. Uso e interface
Python 3.11 recomendado; Windows instalar.bat e iniciar.bat; Linux/macOS instalar.sh e iniciar.sh. Primeira execução pode baixar pesos com consentimento explícito; posterior pode utilizar cache offline. Exemplos:
- python -m votra --source 0 --download-models
- python -m votra --source video.mp4 --headless --max-frames 30 --export-every 10
- python -m votra --source stereo.mp4 --mode stereo-sbs --intrinsics 700 700 320 240 --baseline-m 0.12
Os números de calibração são exemplos, não parâmetros universais. Janela atual exibe caixas, ID, classe, score e Z/relativo/desconhecido. S exporta imagens antes/depois, mapa, JSON e PLY quando métrico; Q/Esc fecha. Nenhum frame salvo sem comando explícito. Não publicar streams privados ou credenciais.

## 6. Validação e continuidade
Teste existente: python -m unittest discover -s tests -v. Casos incluem profundidade sem metros fictícios, escala estéreo, ausência e mistura de profundidade, rastreamento e multiescala. Testes lidos, não executados nesta revisão documental. Homologação de câmera física, modelos neurais e precisão em metros ainda não demonstrada. Próximas etapas: calibrador, sincronização de pares, sensor RGB-D/ToF/LiDAR, segmentação por instância, mapa e pose, desempenho, interface desktop e instaladores. Medir erros em distâncias reais e condições de luz/movimento; preservar abstenção.

## 7. Capturas
Prints reais da janela webcam, cena estéreo calibrada, saída desconhecida e exportação PLY ainda pendentes de coleta. Não substituir por arte conceitual. Registrar commit, câmera, resolução, modo, calibração e data; usar cenários autorizados sem dados privados.

**Fontes:** README.md blob f76d058933e1, ORIGEM.md 0463e8b39030, engine.py 4705dbe87b51, __main__.py 9b1b9d3e83b8, tests/test_engine.py 1621f72cc22e.

## 8. Rodada de continuidade — base temporal
Foi identificada no código a utilização do relógio de processamento para rastreamento de vídeos. A melhoria separa tempo de captura e tempo estimado de vídeo: índice/FPS nominal para arquivo, abstenção de velocidades quando FPS é inválido, relógio de retorno de captura para câmeras. O JSON declara fonte, unidade e caráter aproximado da velocidade. Arquivos votra/timebase.py e tests/test_timebase.py; integração em [commit ce72c2e](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/ce72c2ec7306fdfdd6b7b5e355533f717d8f5e87). Vídeo de taxa variável e latência física continuam pendentes de validação. CI da alteração: execução 49445355337 concluída com sucesso (testes automatizados; não inclui homologação física).

## 9. Evoluções V0.2–V0.3 e continuidade — 15/12/2026
A versão observada no README do projeto é V0.3.0. V0.2 acrescenta calibração estéreo por tabuleiro, validação epipolar em pares reservados, perfil de retificação e rastreamento que não associa classes incompatíveis. V0.3 acrescenta segmentação opcional por aparência (GrabCut), fallback para amostra central, distinção entre Z óptico, distância radial e extensão visível robusta (não dimensão total), memória de observações limitada a 30 quadros de ausência e 256 entradas. As máscaras, IDs e medidas permanecem candidatos; não há mapa global nem precisão física homologada. [V0.3](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/575b8121ac0be89d2a66a1d652a78abb268afc70).

Nesta rodada foi implementado pacote de evidência transacional: exportação em pasta temporária, manifesto SHA-256 e tamanho por arquivo, publicação por renomeação somente após sucesso e verificador local `python -m votra.export_bundle resultados/ID`. Falha de gravação não publica pasta final; interrupção abrupta pode deixar pasta temporária. Não há assinatura digital nem prova de exatidão. Testes cobrem adulteração, gravação incompleta, arquivo vazio, arquivo extra, exportações distintas, exportação métrica real com dados sintéticos e falha simulada de escrita. [Integração](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/cf09fe878f40afd12fed048dd6dc5767095e6434), [testes](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/23a2b9792cd8aec2e2ee083c1deb4ac4c1b58d37), [CI aprovada](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/49461234745). Capturas reais e calibração em hardware continuam pendentes.


## 10. Evolução V0.4 (15/12/2026)
O código passou a aceitar grades 2/3/4, com 4/9/16 recortes sobrepostos mais imagem integral, limiar configurável, rejeição de duplicatas de bordas e origem de detecções. Diagnóstico de exposição, contraste, nitidez heurística, tamanho aparente, ângulo com intrínsecos e tempos internos. Sensibilidade estéreo a 0,5 pixel é teórica, não precisão medida. Mais recortes têm custo de inferência.
Duas câmeras USB: `python -m votra --source 0 --right-camera 1 --mode stereo-sbs --stereo-profile calibracao.json --static-pair`. Requer par calibrado e cena estática; grab/retrieve mede intervalo de retorno, não exposição sincronizada. Tolerância padrão 30 ms e interrupção após 30 rejeições consecutivas. Velocidades desativadas no modo par USB. Não usar esse modo para controle de robôs ou objetos em movimento. Testes físicos e precisão continuam pendentes.
[Commit](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/ee38e694ebbc93de80122a5d040fe5dc10a7fe21) · [CI sintética aprovada](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/49461977503).


## 11. Rodada PTSA — diagnóstico de movimento e proteção temporal (15/12/2026)
Linha de base: 4deb6f5be491150de78156c77a0730242719b9fe. [PR 3](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/pull/3), branch ptsa/visao-20261215. [Motor de movimento](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/ae84311197f54d4f2be2fb693836700545e5698c) e [proteção temporal](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/1975a64b82a845d2f7de514e770341981802f751). Não incorporados à versão oficial.
- votra/motion_check.py: cantos Shi–Tomasi, fluxo Lucas–Kanade bidirecional, ajuste afim RANSAC e distribuição espacial mínima. Retorna unknown, dominant_motion ou low_image_motion; informa suporte, transformação e movimento mediano em pixels. Não é prova de movimento da câmera: objetos dominantes, corte, desfoque, paralaxe e iluminação podem confundir.
- votra/__main__.py: opção explícita --motion-check, JSON image_motion. Se --fixed-camera também for usado e o movimento for dominante ou desconhecido, velocidades métricas são bloqueadas. O segundo commit invalida posições/velocidades métricas anteriores no rastreador, preservando IDs e observação visual. Baixo movimento não demonstra imobilidade física e não torna a saída apta a controle de robôs.
- Uso no checkout candidato: `python -m votra --source video.mp4 --mode rgb --motion-check --headless --max-frames 100 --export-every 10`. Para estéreo, usar calibração real, modo correspondente e --motion-check; --fixed-camera somente se fisicamente fixa. Pesos devem estar em cache ou usar --download-models explicitamente.
- [CI 49594029923](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/49594029923): 46 testes aprovados, incluindo 100 translações sintéticas com pares idênticos, textura insuficiente e reset. Segundo candidato acrescenta teste de retomada do histórico métrico. [CI final 49594515056](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/49594515056): 47 testes aprovados, log do job 152720712196 conferido. Verde para os contratos sintéticos de diagnóstico e invalidação de histórico; não é homologação física.
- Reproduzir `python -m unittest discover -s tests -v`. As 100 sementes são casos parametrizados, não ciclos PTSA independentes.

## 12. Critérios de aceite, melhorias e vizinhança
| Domínio | Estado e próximo critério |
|---|---|
| Captura USB/arquivo/rede | Código existente; validar matriz de câmeras, codecs, latência, perda de quadros e recuperação sem reutilizar imagens. |
| Reconhecimento DETR | Classes fechadas; medir precisão/recall em acervo anotado, objetos pequenos e desconhecidos. A varredura em blocos não cria detalhe físico. |
| Monocular | Relativo, sem metros. Executar pesos reais, medir ordenação e robustez em condições distintas. |
| Estéreo | Calibração métrica obrigatória, distâncias de referência, erro por cobertura, luz, alcance; par USB é restrito a cena estática e não sincronizado por hardware. |
| Segmentação e contornos | GrabCut candidato, comparar máscaras com verdade de referência, rejeitar falhas. |
| Movimento e velocidade | Diagnóstico novo em pixels; ensaios com câmera imóvel/móvel, objetos em movimento e múltiplas profundidades, medir falsos positivos, timestamp real e erro em m/s. |
| Pose, SLAM e mapa | Snapshots OTA preservados, integração não finalizada. Validar pose 6DoF, deriva, relocalização e mapa persistente. |
| Sensores e robótica | RGB-D/ToF/LiDAR, sincronização de hardware e ROS 2 são metas; não aciona robôs hoje. |
| Distribuição | CLI e janela OpenCV; desktop completo, instalador único por plataforma, segurança e benchmark de GPU ainda pendentes. |
| Aprendizado | Guardar observações e experiências não prova treino neural. Exigir acervo com consentimento, splits, pesos versionados, comparação e rollback. |
VOTRA pode consumir contornos do OCROTA e relações/memória do OTA por contrato versionado. CIS pode tratar artefatos sem inventar evidência; MRC, padrões; HIP, consistência. Preservar distinção entre ausência, candidato e evidência confirmada. Não foram produzidas novas capturas físicas nesta rodada. Rollback por não incorporar o PR ou reverter commits após integração.

## 13. Continuidade PTSA — pose relativa métrica e inferência neural
- [Commit pose](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/2d0af2343805771b9607645ef7d8d4ae7680bab9): votra/relative_pose.py integra ORB/PnP do OTA ao fluxo estéreo calibrado por opção --relative-pose-static-scene. Exige declaração de cena estática, rejeita lacunas e mudança de calibração, valida transformação rígida e confronta projeção do quadro anterior com profundidade atual. Retorna transformação relativa candidata ou desconhecida. Não concatena poses nem gera mapa persistente; não é SLAM nem validação física. Incompatível com --fixed-camera e par USB não sincronizado.
- [CI da pose](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/49596955806): 50 testes aprovados, incluindo ORB/PnP real em imagem renderizada transladada com profundidade analítica, rejeição de inconsistência e baixa cobertura/textura. Não mede pose em câmera física.
- [Commit neural](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/e314c0e07724af23734e9c674fef8a656c4224b3): bancada tests/neural_smoke.py usa DETR e Depth Anything V2 com pesos públicos, fotografia pública astronaut, exige detecção de pessoa e ausência de metros ou coordenadas métricas no modo relativo. Motor monocular rejeita checkpoints não relativos. [CI neural](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/49597266592) concluída com sucesso (job 152730533548, log verificado). DETR retornou person (score 0,9979309) e cell phone (score 0,8644683, rótulo candidato não conferido por anotação); profundidade relativa e ausência de metros aprovadas. Artefato neural-smoke publicado. Verde para execução dos dois motores e contrato em uma fotografia, não para acurácia generalizada. Não valida classes abertas, distância física nem controle de robô.
- PR 3 aberto. Mapa global, fusão de vistas e relocalização continuam pendentes.

## 14. Continuidade PTSA — mapa local persistente (15/12/2026)
- [Mapa local](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/b82e98799daf12dbc8fd49149285d145539d06f4): reaproveita SceneFusion e SpatialMemory do OTA (commit a6b10695f9444786974fb4226a6f607400f9e97f) com origem registrada em ORIGEM.md. Acumula coordenadas métricas no referencial da primeira câmera somente enquanto a cadeia de poses consecutivas for aceita. Limites padrão: 300 quadros, 250 mil voxels, voxel 5 cm, stride 4. Interrompe permanentemente a fusão em rejeição, lacuna, falta de suporte ou limite; não cria origem falsa. Salva ao encerrar normalmente apenas se solicitado explicitamente: observados.ply, multivista.ply, checkpoint mapa.npz e trajetória mapa.json, em pasta nova. Exemplo: `python -m votra --source video-estereo.mp4 --mode stereo-sbs --stereo-profile calibracao.json --relative-pose-static-scene --map-out mapa-novo --headless --max-frames 100`. A cena estática e sincronização são pré-requisitos; geometria e cores salvas podem ser sensíveis. Não é SLAM, não mede deriva, não faz fechamento de ciclo nem relocalização. Checkpoint recupera dados para consulta, não retoma captura automaticamente. Não usar para controle de robô.
- [Validação integrada](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/92fdb351b863de8eb3001cc6f07ce01681712633): bloqueia mudança de resolução ou intrínsecos e exercita ORB/PnP real em sequência renderizada de três quadros com translação analítica, rejeição de quadro sem textura, recuperação de checkpoint, capacidade e lacunas.
- [Regressão](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/49599161338): concluída com sucesso, 55 testes aprovados; o teste de cadeia real ORB/PnP em sequência renderizada passou, assim como restauração, limites, calibração e rejeição. Verde no contrato de mapa local e checkpoint testados, não homologação de trajetória ou deriva física. PR 3 aberto. O mapa local é nova capacidade do candidato, não homologação física ou mapeamento global.

## 15. Continuidade PTSA — detecção de revisitas e resíduo de pose (15/12/2026)
- [Implementação](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/704aff391cf9f1fff41c6b72c12308dfdcb20a5a): votra/revisit.py retém até 12 quadros-chave (intervalo 10, separação mínima 30, resolução máxima 1920×1080), prioriza até três referências pela proximidade da trajetória e verifica ORB/PnP e consistência da profundidade. Quando encontra candidato, compara pose alternativa e trajetória em metros/graus, sem corrigir o mapa. `--revisit-check` requer `--map-out`; relatórios candidatos são preservados em mapa.json. Não grava quadros-chave no disco, não retoma mapa interrompido e não é fechamento de ciclo SLAM.
- [Regressão](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/49606047786): 57 testes aprovados. Novo teste executou revisita renderizada com erro de trajetória injetado de 0,12 m e tolerância de 0,04 m; verificou referência e ausência de correção. Quadro sem textura, capacidade e ordem também aprovados. Verde no contrato de diagnóstico, não homologação física nem correção automática. PR 3 permanece aberto.

## 16. Continuidade PTSA — relocalização candidata após interrupção (15/12/2026)
- [Commit](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/dce0c5d203385167696ef75983f7930fb913c82a): votra/relocalization.py compara quadro atual com quadros-chave métricos retidos, exige ao menos duas referências verificadas por ORB/PnP e consistência de profundidade, concordância de todas as poses aceitas dentro de 0,12 m e 5 graus por padrão. Reporta referência, desacordo e pose candidata ou desconhecida. `--relocalization-check` exige `--revisit-check` e `--map-out`; após perda da cadeia, avalia a cada 10 quadros, registra até 30 diagnósticos em mapa.json. Não reativa fusão, não corrige mapa e não certifica localização. Repetição visual e deriva compartilhada podem produzir falsos candidatos.
- [CI](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/49611108765): concluída com sucesso: 59 testes aprovados. Testes de duas referências métricas renderizadas concordantes, poses conflitantes, referência insuficiente e ausência de textura passaram; nenhuma retomada automática de mapa. Validação física, fechamento de ciclo e reconstrução do mapa corrigido pendentes. PR 3 aberto.

## 17. Rodada 9 — correção candidata de deriva translacional (15/12/2026)
[Commit 24a68ec](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/24a68ec8690544ada26eda43d071307a088be324): votra.pose_graph otimiza translações por mínimos quadrados ponderados, usando trajetória consecutiva e diagnósticos de revisita. Ancora primeira pose, conserva rotações, rejeita baixo suporte, discrepância angular >5 graus, correções excessivas e conflitos. Comando: python -m votra.pose_graph mapa-novo/mapa.json --out correcao.json. Trajetória candidata separada, resíduos antes/depois, sem modificar PLY/NPZ; geometria requer nova fusão dos quadros. Não é SLAM completo. [CI](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/49617884849): 62 testes aprovados; 50 trajetórias analíticas com deriva linear de 0,05–0,25 m, erro translacional absoluto médio candidato inferior a 25% do inicial em todos os casos; rejeição de laços conflitantes, grandes, lacunas e falta de revisita aprovada. Sem avaliação física. PR 3 aberto.
