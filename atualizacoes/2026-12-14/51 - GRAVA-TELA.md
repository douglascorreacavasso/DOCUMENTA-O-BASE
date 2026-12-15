# 51 - GRAVA-TELA — V12 — recuperação e sincronia

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao acervo Word existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/GRAVA-TELA).

README blob 451688e9d1c4: recuperação de vídeo segmentado em 30 s (V4), central de recuperação (V5), WAV opcional (V6), PCM contínuo 48 kHz em disco (V7), recuperação visual PCM (V8), monitor CPU/RAM/FPS/disco (V9), GPU NVIDIA e desvio de duração (V10), compensação CFR limitada (V11), ajuste manual de áudio local -5000 a +5000 ms (V12). A captura interrompida pode perder a parte aberta; arquivos originais preservados.

**Fluxo:** selecionar fontes autorizadas → gravar vídeo/áudio em disco → monitorar cadência → finalizar com FFmpeg → exportar MP4; interrupção → selecionar partes fechadas/PCM → recuperar arquivo novo. Ajuste manual não corrige deriva de hardware; não se aplica a remoto/multi/recuperação. Remoto original não cifrado; somente rede confiável/VPN com consentimento.

**Validação:** captura longa, queda abrupta, recuperação com/sem WAV, disco insuficiente, latência, offsets positivo/negativo, exportação sem sobrescrita. [Manual](https://github.com/douglascorreacavasso/GRAVA-TELA/blob/main/LEIA-ME.md). Capturas atuais do monitor e recuperação não conferidas.

**Estado da evidência:** leitura de fontes do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
