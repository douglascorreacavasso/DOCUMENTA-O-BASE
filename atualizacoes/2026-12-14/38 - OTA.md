# 38 - OTA — percepção espacial V14

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao documento Word numerado existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/OTA) · [Commit observado](https://github.com/douglascorreacavasso/OTA/commit/b308c3e08586fedb6219fdbb151ce6cd5f8f94a5).

Histórico de V10–V14: incerteza e descontinuidades, grade volumétrica de observações/superfícies/conflitos, pipeline com operações de mapa e pose, painel offline e comparação de profundidade métrica alinhada de câmera fixa. V14 usa ota/mudancas3d.py. O relatório do commit declara teste com foto real e mudanças digitais: 4.307/4.339 pixels mais próximos, 4.800/4.800 mais distantes, sem positivos fora das regiões injetadas; 13 regressões nos modos disponíveis. Não equivale a vídeo temporal real.

**Fluxo:** quadro(s) e calibração → mapa de profundidade/qualidade → superfícies e relações → registro espacial → comparação alinhada → diagnóstico visual/exportação. [Relatório V14](https://github.com/douglascorreacavasso/OTA/blob/main/documentos/MUDANCAS_3D_V14.md), [painel V13](https://github.com/douglascorreacavasso/OTA/blob/main/documentos/PAINEL_3D_V13.md).

**Limites:** modelos neurais, movimento de câmera e integração desktop pendentes de confirmação; VOTRA permanece proposta separada de câmera ao vivo. Imagens de diagnóstico relatadas no projeto, capturas da interface atual não conferidas.

**Estado da evidência:** leitura de fontes e histórico do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
