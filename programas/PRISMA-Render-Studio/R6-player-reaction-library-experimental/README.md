# PRISMA–PLAYER: biblioteca RGBA R6 candidata experimental

Este experimento preserva quadros PNG RGBA autorizados por conteúdo, cria APNG silencioso com tempos variáveis e registra componentes `player-component-v1` em um ProjectStore separado. Usa PlayerAnimationAssembly, PlayerComponentMemory e ProjectStore existentes; reutiliza a fila nativa, worker, processo FFmpeg e verificação ffprobe do PRISMA R3. Não altera PRISMA R5 estável, main, o PLAYER instalado ou o mascote do ChatGPT. Sem rede, áudio, API HTTP ou acesso a caminhos vindos do manifesto.

## Contrato
- Manifesto `prisma.rgba-sequence-library/1`: 1–100 clips, ID estrito, 1–16 PNGs por clip, nome do arquivo interno pelo SHA256, máximo 256×256, 10–2000 ms por frame múltiplo de 10, limite total 10s.
- PNG RGBA e SHA verificados; APNG decodificado integralmente com RGBA/alpha/BBox/duração exatos; ffprobe confirma somente stream de vídeo. Cache candidato por hash da ordem, timing, encoder e FFmpeg; quota e recusa de cache incompleto ou corrompido sem sobrescrever. É bancada de processo único; cache multiprocesso, autorização de chamador e integração UI ainda pendentes.
- Trajetória 2D com x/y normalizados e posição interpolada; o módulo copia exclusivamente pixels existentes, com transparência fora do envelope, recusa clipping e tempos inválidos.
- Biblioteca é registro isolado, idempotente por conteúdo, revisão esperada obrigatória para mudanças; preserva itens já renderizados. Não é migração da biblioteca de produção.

## Reprodução apenas sintética
Prepare cópias locais das fontes autorizadas: PLAYER branch `candidate/player-creator-r1`, DOCUMENTA-O-BASE commit `2c988bf66d51d4dede1fe0165d8bfdce9ea605fc`. Execute `python prepare_pins.py --player-checkout <clone> --documenta-checkout <clone>`; nenhum download nem sobrescrita. Requer Node.js, Python com Pillow e FFmpeg/ffprobe. Em uma cópia nova da bancada:
- `python -B test_synthetic.py`: 4 quadros de fixture geométrica simples, 560ms, RGBA/alpha/BBox exatos, sem áudio; cache hit verificado, cache temporário corrompido recusado; 100 IDs fictícios (1 renderizado), persistência, reabertura e reimportação sem duplicata verificadas.
- `node test_trajectory_synthetic.js`: 17 quadros transladados de fixture simples, subida monotônica, órbita fechada, sem alteração de pixels visíveis; recusa de recorte e endpoint inválido.
- Testes adicionais do lote privado: manifesto recusou 9 casos inválidos, regressões nativas R4 tile/ribbon aprovadas (12 quadros silenciosos cada). Nenhuma imagem pessoal, atlas, vídeo ou registro privado foi publicado aqui.

**Estado: experimental, sem promoção ou instalação.** Não tratar interpretações semânticas de reações compostas como novas poses originais. O usuário mantém arte e recibos privados em pacote separado.
