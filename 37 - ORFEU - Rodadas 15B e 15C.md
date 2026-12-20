# 37 — ORFEU | Continuidade 15B e 15C
Data de acompanhamento: 19/12/2026.
Autor do projeto: Douglas Corrêa Cavasso.
Repositório: https://github.com/douglascorreacavasso/ORFEU

## Instalação e continuidade
- ZIP 15A: https://github.com/douglascorreacavasso/ORFEU/actions/runs/50287124861/artifacts/17221099375
- SHA-256 do ZIP: `502874c01adbcccb8595b7ad673e7dbd0494196233235adcc5f1415d64b3e7b4`.
- Conferência de 197 blobs Git idênticos. Instalação Linux isolada: 138 testes de regressão e seis de integração aprovados. A máquina Windows pessoal não foi acessada.
- 15B: Central de Projetos SQLite, migração preservando o JSON original, exportação, integração com arranjador, raiz externa opt-in e inventário SHA-256.
- Revisão corrigida: https://github.com/douglascorreacavasso/ORFEU/commit/16ec4ab3ad79f88b018a56cb13542410c7664994
- 15C: candidato EXE 1.0.16, Inno Setup e PyInstaller, dados externos, atualização via infraestrutura existente, teste de upgrade sintético e preservação do banco.
- Revisão corrigida: https://github.com/douglascorreacavasso/ORFEU/commit/c688327b6a893c8a9d9e69e99309ec7bfa0d8d25

## Evidências em 19/12/2026
- 158/158 testes locais `test_*.py` na árvore candidata final.
- Auditoria 15B: 154/154 testes na CI e captura Playwright aprovada. PNGs reais: https://github.com/douglascorreacavasso/ORFEU/actions/runs/50378504312/artifacts/17263341799
- Instalações Windows, Linux e macOS executadas no workflow 50378504586; Windows e macOS encontraram duas comparações não canônicas de caminhos temporários. Corrigidas as comparações e acrescentado teste de alias; nova homologação em execução.
- CI 15B corrigida: https://github.com/douglascorreacavasso/ORFEU/actions/runs/50562665226
- CI EXE 15C: https://github.com/douglascorreacavasso/ORFEU/actions/runs/50562669932

## Limites
A versão estável 15A foi preservada, sem forçar alteração de main. O EXE não é ainda homologado: compilação, instalação e upgrade Windows efetivos precisam terminar. Motores neurais opcionais e pesos não estão incluídos no candidato EXE. A migração copia apenas dados reconhecidos, sem excluir ou substituir a origem. A atualização automática via Release depende dos artefatos oficiais, inclusive SHA256.txt. Este registro complementa, sem substituir, o documento oficial original.

## Fechamento da rodada 15B
- Windows, Linux e macOS: 82/82 testes em cada sistema (246 execuções), instalações limpas aprovadas.
- Auditoria visual final aprovada: https://github.com/douglascorreacavasso/ORFEU/actions/runs/50562665285/artifacts/17339228911
- ZIP homologado 15B: https://github.com/douglascorreacavasso/ORFEU/actions/runs/50562665226/artifacts/17339871463
- Main avançada por fast-forward para `16ec4ab3ad79f88b018a56cb13542410c7664994`; histórico 15A preservado. O registro anterior de main preservada se referia ao momento antes da homologação.
- Candidato EXE 15C: PyInstaller concluído, Inno Setup ainda em execução. Não promovido.
