# PRISMA Render Studio R2 — recorte de execução real 
R1 permanece intacto (commit 024ef22aa6e961e27b0b6d2cae7ec5f5aa29935a). Primeira integração real **FFmpeg CPU** com o contrato do rascunho de UI R1. Nenhuma leitura de mídia pessoal. Fonte sintética autoral criada por Python (24 PPM 320×180, animação prisma; WAV PCM 48 kHz), escalada 1280×720 via FFmpeg. Evita prometer formatos não testados.

```sh
python -B encode_demo.py --plan synthetic-plan.json --run run-test-r2
python -B test_encoder.py
```

Executar em diretório próprio autorizado e sem instalação; nomes run-* restritos, diretório existente recusado. CLI só aceita synthetic-plan.json, formato MP4 H.264, 1280×720, 24 FPS, CPU; qualidade 0–100 convertida para CRF; cache E: é apenas campo de rascunho e não é acessado. Não executa outros itens da fila, caminhos do plano, shell ou comandos arbitrários. O JSON tem o mesmo formato produzido pela UI R1, fixture construída pelo módulo real app.js; GUI ainda não chama CLI.

FFmpeg 7.1.6 + ffprobe existentes. Resultado real: 24 quadros H.264 yuv420p, 24 fps, 1280×720, AAC mono 48 kHz, 1,0 s, 64.039 bytes, encode 0,914653 s (uma execução, sem benchmark ou promessa de velocidade), decodificação integral realizada sem erro. SHA256 do MP4 `d1498e96c4b94aa6efaa288ae7a270cef0e72ec0020b3f63361189cd1afbbfd0`. 14/14 negativas: formato, resolução, FPS, GPU, cache C:, valores inválidos, comando, saída fora do diretório/regravação. A capa é quadro extraído do MP4 real, não screenshot da GUI. Página evidencia.html usa o layout R1 para exibir vídeo local e recibo, não executa motor; reprodução navegador ainda não testada.

Sem instalação, sem rede, sem C:, sem GPU, sem render 3D/USD/MoonRay, sem integração externa ou suporte generalizado. Próximo gate: consumidor R1→executor local controlado via IPC/CLI, lista de formatos verificados, tratamento de erro/timeout, checkpoints, e render Blender CPU com cena autoral.
