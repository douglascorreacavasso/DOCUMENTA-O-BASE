# IMAGINE 0.3.0-alpha — rodada 1/5
17/12/2026 | Autor e direção: Douglas Corrêa Cavasso. Preserva V0.2 e os requisitos do Protocolo Universal e PTSA. Escopo: conectividade neural, recuperação, mimetismo inicial, benchmark fotográfico, receita de instalação. Não é homologação.
## Implementações
- app/neural.py: workflow nativo fixo ComfyUI 127.0.0.1:8188, /prompt, client ID, /ws progresso de nó, /queue, /history e /view. Tk assíncrono por thread e fila, camada no documento de origem. Fallback procedural real em conexão recusada antes do envio, sem sobrescrever camadas. Sem repetição automática de POST incerto; parar consulta local não cancela servidor. Teste de HTTP fixture e mensagens WebSocket simuladas, retorno em camada verificado na GUI. Inferência real não executada (porta recusada, sem CUDA/checkpoint). Documentação: https://github.com/Comfy-Org/docs/blob/main/development/comfyui-server/comms_routes.mdx .
- app/recovery.py: autosave 15 s fora de aula, pacote autocontido, temporário/fsync/replace, snapshot por sessão. Ensaio GUI com processo morto após timer e recuperação em outra instância. Teste de falha de replace preserva anterior. Snapshots antigos preservados; retenção e identificação de sessão ativa pendentes. Não garante os últimos 15 s ou falhas físicas; gravação síncrona pode pausar UI em projetos grandes.
- app/reference.py: paleta quantizada, brilho/contraste, bordas e composição 3×3; geração procedural editável com referência cromática/espacial, sem copiar pixels ou semântica. Não usa referência no ComfyUI.
- instaladores: receita PyInstaller/Inno Setup V0.3, workflow Windows manual e ensaio instalação/GUI/desinstalação em runner limpo, não executados. Smoke GUI local Linux aprovado. Nenhum EXE, Windows ou rollback homologado.
## Evidências locais
26/26 unitários (20 anteriores + 6 novos), compileall, GUI Xvfb: regressão V0.2, fallback real, inserção da resposta fixture, referência, autosave periódico, fechamento forçado e recuperação. Primeira passagem revelou callbacks Tk após fechar; cancelamento dos timers implementado e ensaio repetido sem erro. Cinco capturas reais Linux (configuração ComfyUI, fallback, paleta, composição, recuperação); não são provas de inferência real ou Windows.
## Benchmark
CPU Linux Python 3.13.5/Pillow 12.3.0; cinco fotografias scikit-image astronaut, coffee, chelsea, rocket, hubble_deep_field (fontes 451×300 a 1000×872, reutilizadas em camadas, sem originais redistribuídos). Três amostras após aquecimento. Medianas:
| Canvas | Camadas | ms |
|---|---:|---:|
|1080×1080|5|185,49|
|1920×1920|10|833,79|
|3840×2160|5|915,36|
|1080×1080|20|692,56|
Análise de referência 43,99 ms, geração+render 16,59 ms; RSS pico processo 214496 KiB. Não comparar com 100 formas da V0.2; não é foto nativa 4K/RAW. Cargas maiores excederam limite do executor em duas tentativas. JSON e script no pacote local. Fonte https://scikit-image.org/docs/stable/api/skimage.data.html .
## Publicação
Pacote fonte local IMAGINE-0.3.0-alpha-fonte.zip, SHA-256 6e83ff7252efc5f0c549dd5c35bac56365ca3af29d8a70278b15d124298a4460. Repositório próprio consultado: 404, criação indisponível na conexão. Estrutura pronta para importar na raiz; documentação central efetivamente publicada, pacote não hospedado no GitHub. Não criar link fictício. Instalação ComfyUI Windows: https://github.com/Comfy-Org/ComfyUI/releases e https://github.com/Comfy-Org/ComfyUI/blob/master/docs/installation.md ; versão portátil adequada à GPU, checkpoint licenciado em models/checkpoints, launcher adequado, confirmar 127.0.0.1:8188, usar botão ComfyUI.
## Próxima rodada
Contratos FOTON/VID&A/Criador, verificação dos ativos e metadados, testes ponta a ponta; aprendizado especializado e acabamento posterior. Inferência real e instalação Windows permanecem bloqueadores de homologação. Não declarar 100%.