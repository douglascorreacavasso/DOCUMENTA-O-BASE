# 38 — OTA — Observação e percepção visual digital
**Idealização e desenvolvimento:** Douglas Corrêa Cavasso · **Revisão técnica:** 15/12/2026 · **Estado:** núcleo digital histórico; módulos espaciais V14; candidato PTSA de revisão digital e OCR.
[Repositório](https://github.com/douglascorreacavasso/OTA) · [Word histórico](38%20-%20OTA.docx) · [Revisão V14 anterior](atualizacoes/2026-12-14/38%20-%20OTA.md).
Este é o documento técnico individual corrente em Markdown. O Word anterior é preservado integralmente; não houve revisão visual nem alteração dos seus bytes.

## 1. Objetivo, público e fronteiras
Observar o ambiente digital e interpretar mudanças em telas, interfaces e sequências de atividade. Destina-se à auditoria de interfaces, mimetismo visual, revisão de vídeos, apoio a agentes e investigação de defeitos. Diferenciar pixel, elemento reconhecido, ação observada, relação inferida e interpretação não confirmada. Não operar sensores nem capturar telas de terceiros sem autorização. OCROTA é o especialista em geometria de imagens; VOTRA é o especialista em percepção do ambiente físico.

## 2. Inventário técnico
| Subsistema | Implementação e estado |
|---|---|
| Captura e leitor originais | DESENHO.md, ESTADO.md e DOCUMENTACAO.md descrevem observação de tela, grafo de UI, OCR e leitor próprio; fonte original integral não está disponível descompactada na raiz. Integração desktop e reprodutibilidade pendentes. |
| Revisão de capturas | ota/screen_review.py, candidato PTSA; diferença por canal, limiar, componentes conectados, caixas e área de alteração. |
| Revisão temporal | Mesmo módulo; arquivo de vídeo local, sequência de diferenças entre quadros, índice e segundos nominais se FPS válido. |
| OCR de screenshot | ota/screen_ocr.py, candidato PTSA; Tesseract local, TSV, palavra, caixa em pixels, confiança do motor e filtragem. Não é o leitor neural histórico. |
| Profundidade e regiões | ota/visao3d.py e cena3d.py: estéreo calibrado, monocular relativo opcional, ROI, camadas e projeção XYZ. |
| Planos e rastreamento | planos3d.py e rastreio3d.py: planos candidatos, associação temporal e velocidades condicionadas a requisitos. |
| Fusão e pose | fusao3d.py e pose3d.py: fusão com poses válidas e estimativa relativa com rejeição; não é SLAM automático. |
| Semântica e relações | semantica3d.py e grafo3d.py: SegFormer opcional e relações geométricas; inferência neural ainda não homologada. |
| Memória e volume | memoria3d.py e volume3d.py: persistência por voxels, evidência de superfície/espaço livre/desconhecido/conflito; não malha sólida completa. |
| Qualidade, pipeline e painel | qualidade3d.py, pipeline3d.py, painel3d.py e mudancas3d.py: alertas, relatório offline, mudanças em profundidade alinhada de câmera fixa. |

## 3. Fluxo operacional
```mermaid
flowchart TD
 A[Captura autorizada ou arquivo local] --> B{Origem}
 B -->|Tela / vídeo| C[Diferença de pixels e componentes]
 B -->|Imagem de tela| D[OCR opcional local]
 C --> E[Relatório JSON com mudanças]
 D --> F[Palavras, caixas e confiança]
 B -->|Foto física / estéreo calibrado| G[Pipeline 3D]
 G --> H[Qualidade, regiões, planos, grafo]
 H --> I[Pose e mapa apenas com pré-requisitos]
 I --> J[Relatório e evidência espacial]
```

## 4. Instalação e uso
Python 3.11 recomendado para a nova bancada. Instale NumPy e OpenCV; Tesseract e pacotes de idiomas são externos e opcionais para OCR. O pipeline espacial requer requirements-visao3d.txt e pesos disponíveis para os modos neurais opcionais. Use ambiente virtual. Execute no checkout da branch candidata enquanto não incorporada.
```bash
python -m pip install numpy opencv-python
python -m ota.screen_review antes.png depois.png --out mudancas.json
python -m ota.screen_review tela.avi --out video.json --limit 300
python -m ota.screen_ocr captura.png --out texto.json --language por+eng
python -m unittest tests.test_screen_review tests.test_screen_ocr -v
```
Saídas não sobrescrevem arquivos existentes. O limiar padrão da diferença é 24 níveis por canal, área mínima 6 pixels; ajuste explicitamente conforme imagem. O vídeo usa FPS nominal, não PTS. O OCR aceita apenas idiomas instalados, com tempo limite de execução. O score do Tesseract não é probabilidade calibrada. Mudanças detectadas não revelam por si só qual ação ocorreu.

## 5. Evidência e revisão PTSA de 15/12
- Linha de base do código: a6b10695f9444786974fb4226a6f607400f9e97f.
- [PR 2](https://github.com/douglascorreacavasso/OTA/pull/2): candidato em branch ptsa/visao-20261215. [Commit 1](https://github.com/douglascorreacavasso/OTA/commit/7a046a3d99128ebdb3e29c10d36b2d6813db68f0) e [commit 2](https://github.com/douglascorreacavasso/OTA/commit/ea90e1ee3f54150be80dcbb6f1c7da08a35f36c2).
- [CI 49594413554](https://github.com/douglascorreacavasso/OTA/actions/runs/49594413554): 5 testes aprovados; 100 sementes para alteração/ruído, vídeo MJPG gravado e decodificado, OCR executado com texto renderizado em três escalas e entradas inválidas. São testes controlados, não 100 rodadas PTSA.
- Referência histórica V14: 4307/4339 e 4800/4800 pixels de mudanças digitais detectados em mapa de foto real; treze regressões históricas. Não foi reexecutada a regressão integral V1–V14 neste candidato.
- Estado verde restrito ao contrato testado dos novos motores offline; não implica captura desktop, OCR universal ou interpretação de ações em produção. Nenhuma captura de tela real do novo aplicativo foi produzida.

## 6. Contratos, limites e portões de aceite
Imagens alinhadas de mesma resolução e uint8; diferença de resolução é rejeitada. Compressão intensa, scroll, animações, foco, zoom e pequenas alterações podem produzir alarmes ou perdas. Próximo portão: acervo autorizado de telas e vídeos reais, anotação independente, precisão/recall de mudanças por região, testes por resolução/DPI/tema e taxa de falsos alarmes. Para OCR, CER/WER em português e inglês, pequenos textos, contraste, múltiplas fontes e idiomas. Para leitor próprio, recuperar código e pesos, comparar com baseline, versionar datasets e provar treino em acervo separado. Para 3D, validar modelos neurais e pose em cenas independentes, não converter monocular em metros; integrar o desktop sem regressão.
Instaladores Windows/macOS/Linux, capturas reais, licenças de dependências e distribuição final ainda não homologados.

## 7. Integrações e continuidade
Contrato proposto: entrada autorizada + origem + timestamp/unidade + observações + evidência + incerteza. CIS revisa qualidade, MRC padrões e HIP coerência; OCROTA fornece geometria e VOTRA percepção física, quando necessário. Evitar cópias divergentes por versão e hash. Não confundir guardar experiências com treinamento comprovado. Próximas etapas: captura desktop reproduzível, reconhecimento de UI/ações com rótulos e memória digital, inferência neural, teste de 4K/8K e instalação validada. Preservar todos os módulos anteriores; rollback por não incorporar o PR ou reverter commits após eventual integração.

## 8. Continuidade PTSA — observação de tela e inferência neural
- [Commit de captura delimitada](https://github.com/douglascorreacavasso/OTA/commit/90d057227cfdf5229ae8d34b34e9e262102fa01e): ota/screen_capture.py permite selecionar retângulo de tela, 2–300 quadros, intervalo de 0,2–10 s, consentimento explícito, progresso visível e interrupção Ctrl+C. Grava somente relatório JSON das mudanças e timestamps monotônicos; nenhum pixel é salvo. Comando: `python -m ota.screen_capture --bbox 20 30 800 600 --frames 10 --interval 0.5 --out observacao.json --consent`. Pillow, NumPy e OpenCV necessários. Coordenadas relativas ao retângulo. Limite de área 8K, não benchmark 8K. Os testes injetam a captura, não acessam tela física. DPI, múltiplos monitores, permissões e integração ao desktop histórico permanecem pendentes.
- [CI da rodada 3](https://github.com/douglascorreacavasso/OTA/actions/runs/49596760299) e [regressão posterior](https://github.com/douglascorreacavasso/OTA/actions/runs/49597155397): sete testes aprovados, incluindo 50 casos parametrizados adicionais de captura delimitada e erros do backend, além de revisão e OCR anteriores.
- [Commit neural](https://github.com/douglascorreacavasso/OTA/commit/93552b817972ad8349c0fcb205004124ddb3c9fd): validação de checkpoint exclusivamente relativo no motor monocular, e bancada `python -m tests.neural_smoke` de inferência CPU com pesos públicos Depth Anything V2 e SegFormer em fotografia pública astronaut. Verifica forma, valores finitos, ausência de metros, classes e regiões aceitas. [CI neural](https://github.com/douglascorreacavasso/OTA/actions/runs/49597135674) concluída com sucesso (job 152730068159, log verificado). Inferência efetiva em CPU: 7 regiões semânticas aceitas e 23,0751% de pixels desconhecidos; profundidade relativa finita e sem metros. Artefato neural-smoke publicado. Verde para execução e contrato em uma fotografia, não para precisão generalizada. Não valida leitor neural próprio nem acurácia generalizada.
- PR 2 continua aberto. A observação delimitada está implementada e aprovada no contrato simulado, não no backend físico. Sem instalação nova nem alteração da versão oficial.

## 9. Continuidade PTSA — eventos textuais e memória digital sequencial (15/12/2026)
- [Eventos de tela](https://github.com/douglascorreacavasso/OTA/commit/561bcac12690368a097054f148f5c3d9120f576e): ota/screen_events.py combina diferença real de pixels com OCR de duas capturas alinhadas. Emparelha caixas por sobreposição, prioriza texto igual, exige suporte mínimo de alteração visual e registra substituição candidata, texto recém-detectado ou não mais detectado. Não interpreta clique, intenção, comando ou causa. O texto é exportado apenas por comando explícito; pode conter informação sensível.
- [Memória sequencial](https://github.com/douglascorreacavasso/OTA/commit/9721d65e1e687ff90a7342815f1a9d64b62e12d7): ota/screen_timeline.py processa 2–100 arquivos locais ordenados, OCR uma vez por quadro, SHA-256 dos bytes de entrada, dimensões e transições. Não armazena pixels, não presume timestamp e não treina pesos. Uso: `python -m ota.screen_timeline quadro1.png quadro2.png quadro3.png --out linha.json --consent`. Use material autorizado e proteja o JSON.
- [Regressão final](https://github.com/douglascorreacavasso/OTA/actions/runs/49599010108): 12 testes aprovados, incluindo 100 sementes novas de eventos, abstenção sem alteração visual, OCR real em texto renderizado e verificação de ordenação e hashes. PR 2 permanece aberto. Verde para contratos testados; reconhecimento completo de UI, interpretação de ações, captura física e memória neural não homologados.

## 10. Continuidade PTSA — candidatos de interface (15/12/2026)
- [Implementação](https://github.com/douglascorreacavasso/OTA/commit/b07b5e6be62041600b53fba27201ef92dc21895d): ota/ui_candidates.py reconhece retângulos convexos alinhados aos eixos, deduplica bordas, relaciona palavras de OCR e define hierarquia por inclusão geométrica. Não identifica papel real, clique, intenção ou ação. Comando: `python -m ota.ui_candidates captura.png --out elementos.json --language por+eng --consent`. Exportação local autorizada; texto pode conter informações sensíveis.
- [Falha inicial](https://github.com/douglascorreacavasso/OTA/actions/runs/49605867736): 14 de 15 testes passaram; OCR de quadro inteiro não reconheceu a palavra dentro da moldura. [Correção](https://github.com/douglascorreacavasso/OTA/commit/41ede8f9b503bdc3b73025a0d0d5dbf9222b1a6f) acrescenta OCR limitado no interior dos candidatos sem rótulos, indicação de origem e deduplicação de bordas próximas. [Nova regressão](https://github.com/douglascorreacavasso/OTA/actions/runs/49606157584): concluída com sucesso: 16 testes aprovados, incluindo OCR real no interior e teste específico de segunda leitura. Verde nos contratos testados. Novos cenários: 50 retângulos, hierarquia, quadro vazio, OCR real e segunda leitura. Reconhecimento de controles sem borda, ícones, acessibilidade e ação causal ainda pendentes. PR 2 permanece aberto.

## 11. Continuidade PTSA — aprendizagem neural supervisionada local (15/12/2026)
- [Commit](https://github.com/douglascorreacavasso/OTA/commit/42375de4c615db9b7620997498089ab49fb16449): ota/ui_learning.py extrai 513 atributos de recortes (intensidade, bordas, proporção), treina MLP NumPy 513→32→4 com classes button, field, panel, other. Manifesto JSON de exemplos contém image, role, group, verified=true; requer confirmação humana, hashes únicos e todas as classes em grupos disjuntos de treino/validação. Comando: `python -m ota.ui_learning train exemplos.json --validation-group sessao-teste --out modelo.json --consent`. Predição: `python -m ota.ui_learning predict recorte.png --model modelo.json`. Pesos, hashes, matriz de confusão, acurácia e parâmetros salvos localmente; score não calibrado, abstenção configurável. Não treina a partir de previsões, não altera modelo oficial, não comprova interatividade, não envia recortes. O treinamento não é automaticamente homologado.
- [CI](https://github.com/douglascorreacavasso/OTA/actions/runs/49610847099): 18 testes aprovados; treinamento de 60 recortes sintéticos (48 treino, 12 validação em grupo separado), exige acurácia mínima 90% e teste de abstenção. Não é desempenho em interfaces reais; acurácia exata não foi registrada no log. Acervo humano autorizado, validação cruzada por aplicativos, integração ao detector e GPU ainda pendentes. PR 2 aberto.

## 12. Rodada 9 — integração do classificador de interface (15/12/2026)
[Commit 3ffa527](https://github.com/douglascorreacavasso/OTA/commit/3ffa527c770cb52cf4319f588c29c915e0ad9842): ota.ui_candidates aceita --role-model modelo.json e --role-threshold 0.8, com --consent. Classifica recortes como candidatos, preserva OCR e hierarquia, não executa ações. Sem modelo, mantém comportamento anterior. Rejeita modelos incompatíveis mesmo sem candidatos, grupos de validação inexistentes e duplicatas de pixels decodificados em formatos distintos. Duplicatas aproximadas e validação por aplicativos reais permanecem pendentes. [CI](https://github.com/douglascorreacavasso/OTA/actions/runs/49617528137): 20 testes aprovados, incluindo integração, abstenção, modelo inválido e duplicata PNG/BMP. O teste de integração usa pesos controlados; a rede treinada antes usou dados sintéticos. Sem promoção automática nem homologação de interface física. PR 2 aberto.
