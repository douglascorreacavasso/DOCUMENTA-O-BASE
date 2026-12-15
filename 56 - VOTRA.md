# 56 — VOTRA — Visão Óptica Tridimensional em Robôs e Ambientes
**Idealização:** Douglas Corrêa Cavasso | **Versão observada:** 0.1.0 | **Data:** 14/12/2026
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
