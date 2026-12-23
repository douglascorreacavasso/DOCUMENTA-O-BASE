# PRISMA Render Studio R3 — integração local verificada (candidata)
Base R1 024ef22aa6e961e27b0b6d2cae7ec5f5aa29935a e R2 521c65bb0e049d94b9e0f857b2e579553512bc12 preservadas. R3 acrescenta pasta isolada; nenhuma alteração em main, R1/R2, hardware ou arquivos pessoais. Cloud Linux, FFmpeg/ffprobe 7.1.6, Python 3.12, Node 24. CPU 2 threads de encode; não GPU.
 
## Usar
No checkout candidato, entrar em programas/PRISMA-Render-Studio/R3 e executar:
```sh
python -B local_render.py --run run-prisma-demo
```
Abrir o endereço 127.0.0.1 indicado no console, não expor a rede. O servidor carrega os quatro arquivos R1 originais (hashes verificados), injeta painel R3 separado, preservando 11 mesas. Preparar 720p CPU, escolher Prisma ou Órbita e duração 1–3s, executar rascunho atual. A fila ilustrativa R1 continua inerte; via botão R3, o estado real do app.js gera contrato R1-UI e envelope estrito. Poll de status e progresso; cancelar, repetir tentativa, baixar saída apenas depois de verificada. Ctrl+C encerra.
 
## Segurança e escopo
Bind loopback, Host/Origin estritos, token aleatório por instância, sem CORS, CSP, body JSON máximo 16 KiB e allowlist de routes/assets. Somente MP4 H.264/AAC 720p, 24/30 FPS, CPU, fixture procedural própria, 1–3s (1/2s efetivamente renderizados; 3s só testado cancelamento). Cache E: é campo inerte sem acesso. Não lê caminhos do plano, uploads ou mídias pessoais, nem executa a fila R1. Não shell, argumentos fixos FFmpeg/ffprobe, 8 jobs lógicos por instância, 3 tentativas/job, apenas um worker, máximo MP4 12 MB/tarefa, timeout de subprocesso, geração limitada. Chave de idempotência reaproveita ID dentro da instância; conflito recusado. Retry verifica tentativa esperada, mesmo ID e pasta nova sem sobreposição. Saídas parciais não expostas; SHA rechecado no download. A fila é **em memória apenas**, não retoma após reinício; arquivos e receipts finalizados permanecem no diretório run criado, não sobrescreve diretório existente. Cancelamento durante geração e subprocesso separado real testados; cancelamento durante ffprobe síncrono tem espera até timeout de 20s.
 
## Evidência real
Comando python -B test_http.py. Bateria HTTP real 2 testes/8.706s, várias asserções; primeira execução 1 teste/12.808s antes de sanitização/contraprova de encerramento. Duas execuções produziram **exatamente os mesmos hashes/montantes** abaixo. FFprobe e decodificação completa incluídos; download HTTP comparado a SHA e tamanho do recibo.
 
| Saída | Duração | Frames/FPS | Bytes | Tempo total da rodada final (fixture+encode+probe+decode) |
|---|---:|---|---:|---:|
| A Prisma | 1s | 24/24 | 60795 | 1.362327s |
| B Órbita | 2s | 60/30 | 98431 | 2.575046s |
| C Prisma retry CRF32 | 1s | 24/24 | 31983 | 1.960621s |
 
A SHA256 c9f32228a777a456ce0167b2bec8fea0316a9a1b54f8161eeeebb027299deb5a
B SHA256 2108eb7d77656ed4e2ef360ab061c43fda3e43d9f8846a8f98d331d731ca4294
C SHA256 b73e80cb8caaee815c3bd8bb8ca2dd4c1c1594f898a0e53b3bd1ac701cb87f80
 
4 jobs lógicos: A repetição de envio idempotente e conflito; B fila cancelada, retry mesmo ID/attempt2; C erro real FFmpeg de fixture ausente injetada só no test, retry mesmo ID/attempt2; D cancelamento durante geração. Nenhum download em estados não concluídos; todos os três MP4 renderizados sem erro de decode. Prova separada de subprocesso FFmpeg 64x64 lavfi: cancelado, código de saída255, processo recolhido, sem processo órfão. 10 pedidos inválidos (tipo/tempo/fixture/formato/resolução/FPS/GPU/cache/qualidade/campo comando) recusados sem job, token/Host/Origin e rota path recusados. GET de assets e contrato Node do app.js originais efetivamente testados.
 
## Limites
Progresso é marcos reais de geração (0–25), timestamps FFmpeg (25–90), verificação (91/100), não ETA. A/B não é benchmark de velocidade ou fidelidade. Recibos/traços são em http-proof.json e child-cancel-proof.json; mídias de teste temporárias removidas; sem publicar vídeos ou frames. UI/browser visual não testada (Chromium indisponível no cloud previamente constatado); nenhum print falso. Não é render Blender/MoonRay, EXR, USD, GPU, render de CSS, nem instalador homologado. Não promove nem substitui a versão padrão.

