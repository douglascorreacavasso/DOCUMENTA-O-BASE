# 39 - OCROTA — evolução 28 — visão 3D e OCR

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao documento Word numerado existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/OCROTA).

README blob d55272c40818: estéreo calibrado gera metros; monocular fornece profundidade relativa; máscara separa figura, fundo e desconhecido. Evoluções 2–6: consistência estéreo, ROI, OCR por camadas, PLY, OCR espacial, triangulação preservando descontinuidades; 7–18: visualizadores, regiões, medidas, confiança, consenso SGBM/StereoBM, multiescala, exposição, fotometria, preenchimento conservador e nitidez; 19–28: pipeline unificado e manifesto, desktop, visualizador de pontos/superfícies CPU, medições A–B, JSON/CSV com hash, iluminação, regularização, regiões e diagnóstico preventivo de alinhamento estéreo.

**Fluxo:** imagem/par → diagnóstico e calibração → disparidade/profundidade → máscara e confiança → OCR/segmentação → nuvem/superfície → visualização e medidas → manifesto/exportação. Python 3.10–3.12; ocrota_app.py; diagnostico_estereo.py; --strict-stereo. Não converter monocular em metros sem referência válida.

**Evidência anterior:** benchmark Motorcycle Middlebury: cobertura 82,86%, MAE 1,118 px, IoU camada até 3 m 88,04% versus baseline conceitual 54,21%, Spearman 0,959. Não é comparação com uma versão antiga do OCROTA. Região aceita pode ainda conter erros graves; consenso pode sacrificar cobertura. [Evolução 28](https://github.com/douglascorreacavasso/OCROTA/blob/main/documentos/EVOLUCAO-28.md). Capturas atuais não conferidas.

**Estado da evidência:** leitura de fontes e histórico do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
