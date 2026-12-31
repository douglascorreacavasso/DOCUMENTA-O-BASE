# CROMAVÉU — integração portátil e revisão de evidência

## Problema e solução de arquitetura
- Evitar dependência de caminhos absolutos de clones ou busca geral de módulos em discos. Fontes próprias versionadas em pacote mínimo; identidade estável, hash de bytes e blob Git.
- Resolver caminho histórico por tabela fechada de identidades, preservando o recibo. Verificar identidade, scope e SHA antes de ler; falhar se houver ambiguidade, caminho redirecionado ou hash divergente.
- Carregar módulos verificados, sem shadowing; verificar novamente versões no trabalho. Um erro de dependência bloqueia nova execução; não reclassifica resultado histórico.
- Origem de imagem de referência: source board (proveniência somente), recorte nativo de pixels exatos, representação OCR opcional derivada por interpolação. Resolução e bounding box pertencem ao original e não podem ser inventados. Separar hipótese, revisão humana, validação e promoção.
- O gerador deve consultar evidência por intenção e restrições, nunca substituir hard gates pós-render por preferência; preservar identidade, paleta e legibilidade. DOM semântico e pixels não são intercambiáveis. Sem treino ou promoção automática.

## Teste agregado
9 fontes públicas verificados por hash histórico/Git; 10 testes de integração de fontes, 17 testes de caminhos (1 symlink real sem privilégio, escape simulado recusado), serviço nativo validado em fixture sintética com extração em cinco etapas, OCR local e quatro fábricas. Isso não comprova qualidade visual generalizada nem treinamento. O teste de geração deve ser adicional, com dados sintéticos ou fontes expressamente autorizadas, antes/depois e bloqueios explicáveis.

## Fontes públicas
- [OTA: ota/material_appearance.py](https://github.com/douglascorreacavasso/OTA/blob/main/ota/material_appearance.py) — blob Git `7e9f6f811d03604829a79748dc14f1a4c0b8708a`; SHA-256 `6b3ecd3a2fdc52602148d73f4edb20c71ab10d384ea90f8ed8bef1390e342a7f`.
- [OTA: ota/visao3d.py](https://github.com/douglascorreacavasso/OTA/blob/main/ota/visao3d.py) — blob Git `d11ef5f48809f786858db5e317e92ba3dec92a1b`; SHA-256 `26fae234f21c0bacde6a7fd7b15380329a73c7d5fd6a1614fb597d1c28eaa41b`.
- [OCROTA: programa/motores/ocr_camadas.py](https://github.com/douglascorreacavasso/OCROTA/blob/main/programa/motores/ocr_camadas.py) — blob Git `6dddd281bf35326f5acbc843ad920f5780df68fe`; SHA-256 `9a7bab5e8d9cb8fa8261a2dd3325d39182d6c9860b47e9997db3c075be669b97`.
- [OCROTA: programa/motores/contour_observation.py](https://github.com/douglascorreacavasso/OCROTA/blob/main/programa/motores/contour_observation.py) — blob Git `d542df56d81f4b4c1631435e97e559b55e349e43`; SHA-256 `6143a9d2cf121a5a473e44ffb5286fba7b8936bd91c86f43ecf50a101acdc75b`.
- [F-brica-de-Regras: PROGRAMA/mre.py](https://github.com/douglascorreacavasso/F-brica-de-Regras/blob/main/PROGRAMA/mre.py) — blob Git `ec227fe9845f8582466d64b20f945a44c8ebc316`; SHA-256 `af41e90b366a33609e2e8536e8ae7780c5a873f1556284bd64ddf8d0a8d3c19a`.
- [F-brica-de-Receitas: src/fabrica.py](https://github.com/douglascorreacavasso/F-brica-de-Receitas/blob/main/src/fabrica.py) — blob Git `e89606399074161917cb4e71bf73d2c4e87ce1a4`; SHA-256 `e308a7c86ccba3d489d02c5dca09ec651ea33c0e1c4f620bdd900c76404ff9f3`.
- [F-brica-de-Receitas: src/mrc.py](https://github.com/douglascorreacavasso/F-brica-de-Receitas/blob/main/src/mrc.py) — blob Git `0991e3f6179175ed43287fb804ab0f6d31cfc601`; SHA-256 `e016ca5116dfc24a4fe328058577047995b610a55d482b01fa47a4d3c1162f82`.
- [FABRICA_DE_FORMULAS: fabrica/engine.py](https://github.com/douglascorreacavasso/FABRICA_DE_FORMULAS/blob/main/fabrica/engine.py) — blob Git `c972e4a68b81b61a0411ea41e10ee847f2473eaf`; SHA-256 `05c8acfa32a58e23a97f1a7c42c7a74b6b998ca8bf962c05cd37088cd48b23cf`.
- [Fabrica_Metacognicao: app/cognicao_dados.py](https://github.com/douglascorreacavasso/Fabrica_Metacognicao/blob/main/app/cognicao_dados.py) — blob Git `5d06512983fc18f04f28ad1be1959623d57c90dd`; SHA-256 `d7f18c3d7c6549b6c880689b8507b171bb5ef8e75f568773ec08995760684dce`.

Nota sanitizada, sem dados privados, materiais visuais, caminhos pessoais, código copiado ou artefatos de cliente.
