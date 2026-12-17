# Dossiê de aceite — pilotos R4 e prova complementar central

## Auditoria independente dos artefatos

Conferidos diretamente os ZIPs de evidências e candidatos obtidos dos quatro CIs R4. Cada executável tem cabeçalho MZ, SHA-256 recalculado sobre os bytes do executável, correspondência com o arquivo de hash do CI e resultado.txt com PASS. Nos três pilotos universais também foi comparado o manifesto release.json (hash e tamanho) e verificado HOMOLOGACAO.txt idêntico ao resultado.txt. No MRC a publicação ainda produzirá o manifesto a partir do candidato e das evidências.

| Repo | PR | Commit candidato | CI | Executável (bytes) | SHA-256 |
|---|---|---|---|---:|---|
| New-API | [#1](https://github.com/douglascorreacavasso/New-API/pull/1) | cb52ec77d62057b254bf2d89599b568416106358 | [49922071626](https://github.com/douglascorreacavasso/New-API/actions/runs/49922071626) | 13834666 | ea28d8c55514d2a4b22adcf1c26e7021a933c72dc4a99b7432763768e054854f |
| GRAVA-TELA | [#1](https://github.com/douglascorreacavasso/GRAVA-TELA/pull/1) | c828d252d0f7e20991e6babd9f13dc9ee2d1c6f7 | [49922098624](https://github.com/douglascorreacavasso/GRAVA-TELA/actions/runs/49922098624) | 57170973 | 597a929580e0d7e031441a7ef0a0c7ff1060c5646e46c8a24d3c6a3816d2a80f |
| CMP | [#1](https://github.com/douglascorreacavasso/CMP---Conexao-multi-plataformas/pull/1) | 78b0395e557871bb7491f36e867a1c705d6f67f6 | [49922115085](https://github.com/douglascorreacavasso/CMP---Conexao-multi-plataformas/actions/runs/49922115085) | 8648777 | 8f0bb960288f6409d4f539a8d3be9aa51bfbcdf8bc22fe070fc899af2d127a1f |
| MRC | [#2](https://github.com/douglascorreacavasso/MRC/pull/2) | 1c4ea7b74226001a9c4c9878d836fe653f34e3b7 | [49922221178](https://github.com/douglascorreacavasso/MRC/actions/runs/49922221178) | 112446961 | 93d42633571cf81d9def9468a076577b9ea9635c30f03088aba91de33eded67c |

Os hashes acima são dos candidatos PR, não de Releases futuras. Build novo após merge pode gerar bytes diferentes e precisa de sua própria auditoria.

## Prova complementar

[CI 49935550213](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/49935550213), artefato 17060429504: resultado-local.txt conferido. PASS com execução do setup real pelo atualizador instalado, HTTP simulado. Programa aberto não sofreu encerramento nem download; checksum adulterado recusado; versão, tarefa, dados, fumaça e desinstalação verificados. PR #10 mesclado. Não é prova entre Releases oficiais.

## Estado de autorização

Os quatro PRs acima permanecem abertos, com as cabeças esperadas e CI verde. Nenhuma Release oficial foi localizada nos quatro repositórios na consulta atual. New-API, CMP e GRAVA-TELA retornaram mergeable clean; MRC retornou unknown nessa consulta e deve ser consultado novamente antes de qualquer merge. A atualização das branches por terceiros exige revalidar o head, base e CI. Não mesclar nem publicar sem autorização de Douglas.

## Passos restantes da fase 2

1. Após autorização, verificar os PRs e mesclar somente os pilotos autorizados. Aguardar o CI de main e conferir PASS e os quatro assets da Release correspondente, sem sobrescrever uma Release existente.
2. New-API: publicar v1.0.0; abrir novo PR alterando apenas versão para 1.0.1; testar; obter autorização de merge desse novo PR (ou autorização expressa que já o inclua); publicar v1.0.1.
3. Executar workflow Provar atualização real por Releases com anterior=1.0.0 e atual=1.0.1, conferir resultado.txt, consulta antes/depois e hashes. Se falhar, corrigir infraestrutura, não declarar sucesso e não abrir fase 3.
4. Só com PASS real iniciar os lotes de cinco; nenhum projeto em RELEASE_HOLD recebe publicação prematura.

## Preparação do primeiro lote (somente inspeção; não implantar antes da fase 2)

- Studio Games: package.json 0.4.0, appId br.com.douglas.studiogames, Electron Builder NSIS; manter identidade, diretório e dados do usuário, conferir instalações históricas antes de escolher entre integrar NSIS e empacotar saída unpacked. Smoke abre oficina.html, não vitrine.
- PLAYER: PROGRAMA_V1/desktop.py importa servidor e webview; servidor importa project_store e canonical_store; empacotar web e apenas recursos ativos necessários; declarar dados mutáveis com R6 após conferir nomes reais; thread daemon=False pode impedir fechamento normal. Não corrigir código funcional sem autorização. Testar servidor local, criação/reabertura e persistência de projeto, exclusão de material de referência desnecessário.
- ESCRIBA: PROGRAMA/empacotamento/windows.iss 2.4.24, identidade GUID DD7F92D2-E375-482A-9B3D-085AC93AA2B7, LOCALAPPDATA/Programs/ESCRIBA. Integrar na receita própria mantendo chave de registro com chaves literais, mecanismo incremental, acervo e testes existentes. Releases anteriores com -windows; nova versão, sem sobrescrever.
- EMOTION: workflow windows-desktop.yml gera EMOTION_SETUP_OFFLINE.exe com Go, Electron verificado por hash, --install-only --silent e diretório LOCALAPPDATA/EMOTION/app-1.0.1. A infraestrutura Inno genérica não corresponde automaticamente a esses parâmetros; manter instalador próprio, provar troca de versão, registro, desinstalação e preservação de APPDATA antes de escolher integração.
- BAIXAR-VIDEOS: installer-unico.yml gera INSTALAR_BAIXAR_VIDEOS.exe a partir de extensao-navegadores/instalador-unico/GERAR_INSTALADOR.ps1. Preservar testes de navegadores; distinguir extensão do aplicativo desktop V6. Não empacotar a extensão como se fosse o desktop. Verificar se existe identidade/instalação desktop anterior.

Nenhum destes cinco recebeu alterações de produto nesta rodada.
