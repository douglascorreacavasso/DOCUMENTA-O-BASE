# MOTRIZ: FFmpeg 8.1.1 e Blockbench 5.2.4

Estudo de operações, não redistribuição de produtos e não treinamento. Os envelopes não incluem código upstream, executáveis, mídia, dados privados, nem inferência de que uma receita pronta virou um motor executável.

## FFmpeg 8.1.1: execução nativa Windows

- Binários locais FFmpeg/FFprobe do pacote WinGet Gyan, sem Authenticode. Conferidos byte a byte com as duas entradas do ZIP do [release Gyan](https://github.com/GyanD/codexffmpeg/releases/tag/8.1.1). O ZIP confere com o [manifesto WinGet](https://raw.githubusercontent.com/microsoft/winget-pkgs/master/manifests/g/Gyan/FFmpeg/8.1.1/Gyan.FFmpeg.installer.yaml) (SHA-256 49b28c5f16addd40239a66949973458769b7056fb7752c30ac0d53389d09a552). O release vincula o [código FFmpeg 239f2c733d](https://github.com/FFmpeg/FFmpeg/commit/239f2c733de417201d7ad3b3b8b0d9b63285b2b1).
- 33 operações, 49/49 verificações nativas, fixture criada pelo próprio script. Sem acesso a mídia externa, captura de dispositivos, serviços ou aceleração GPU. Argv literal, sem shell; restrição de protocolos para arquivos locais e pipes. O único encoder externo exercitado é o libx264 que já integra este build.
- Asserções independentes: bytes de padrão de pixels conhecidos, cabeçalho/frames WAV por biblioteca padrão, quadros/pacotes/streams via ffprobe, assinatura PNG, hashes das saídas decodificadas; vários vetores para FPS, recorte, deslocamento PTS, escala e ganho. MP4 faststart foi verificado só nesse arquivo, não é teste de leitor streaming.
- `prova_ffmpeg.py` fixa os hashes verificados antes de rodar. Execute `py -3.14 -B prova_ffmpeg.py` em Windows com a versão exata no caminho do pacote. `fechar_catalogo.py` deriva os envelopes e recibos da prova e do catálogo de referência; não executa os programas.
- Em `vetores-formulas-ffmpeg.jsonl`, duas relações têm três vetores cada, medidos separadamente e com referência aritmética independente (ganho sobre amplitude 2000 e fator sobre intervalo de 0,1 s). Não valida outras fórmulas do catálogo.

## Blockbench 5.2.4: análise de fonte

- Executável instalado Authenticode válido (Jannis Tobias Petersen), SHA-256 20c2e8210ddb66f2536ce6e73e52815761ec1c28e2210f7a2c819a7054bd77a4. Hash do instalador local confere com o asset no [release oficial](https://github.com/JannisX11/blockbench/releases/tag/v5.2.4): b4b33778defb2062d491b028f4502f44db02aaf80ef3b9892c1cb09358350728. O objeto estudado é [a9603c8f](https://github.com/JannisX11/blockbench/commit/a9603c8f144de07ef2fad03102fe0ef648ff014e).
- 47 operações independentes analisadas: limites/pivô/UV de cubo, árvore e grupos, transformação da seleção, UV/ilhas, texturas, Undo/Redo, keyframes, exportação GLTF/GLB e contrato abstrato de codecs. Todas são `fonte-analisada`, não executadas. Não foi usado GUI, projeto real, rede do aplicativo, cliente Electron nem feito teste de plugin.
- Pivôs/UV/outliner se conectam ao estado do projeto e ao preview, Undo depende dos aspectos de cada edição, e o codec glTF delega ao THREE.GLTFExporter. O próximo teste legítimo é um projeto vazio separado em perfil de QA, com cubos/malha/textura próprios, exportação GLB e inspeção por leitor independente. Não é adequado alegar extração de um motor separável a partir das interfaces sozinhas.

## Formato e licenças

`eventos-*.jsonl`: um envelope operacional por ação, contratos/regras/receitas originais, com URL oficial fixada. `referencias-fontes.json`: caminhos e identificadores Git dos blobs (proveniência de arquivos, não teste semântico). `recibos-ffmpeg.jsonl`: hash SHA-256 canônico por registro (JSON UTF-8, chaves ordenadas, separadores sem espaços). Cada recibo vincula a operação, binários identificados, revisão upstream, script e prova integral e casos individuais. Não há recibos nativos Blockbench. `ffmpeg-prova.json` contém somente resultado sintético.

Blockbench declara GPL-3.0-or-later. FFmpeg upstream tem licença dependente de configuração (LGPL/GPL); o build Gyan testado habilita GPL e versão 3. Nada do código ou binário dessas distribuições é incluído. As licenças não tornam alegações ou receitas automaticamente aptas à produção nem à reutilização de código.

