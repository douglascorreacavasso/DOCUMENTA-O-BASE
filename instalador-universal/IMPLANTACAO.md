# Controle da implantação do instalador universal Windows

Atualização em 16/12/2026. Fonte: INDICE-ATUALIZADO.md. Os registros candidatos não equivalem a instaladores existentes confirmados; verificar elegibilidade e estrutura de cada repositório antes de editar. Excluir jogos e aplicações exclusivamente web/mobile; Studio Games e PLAYER são expressamente incluídos. Fase 3 bloqueada até comprovação real de atualização de Release 1.0.0 para 1.0.1. Nenhum PR de produto pode ser mesclado sem autorização de Douglas.

| Nº | Repo | Modo | Versão | PR | CI | Release | Observação/bloqueio |
|---:|---|---|---|---|---|---|---|
| — | DOCUMENTA-O-BASE | central | — | [#1 mesclado](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/pull/1); [#2 mesclado](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/pull/2) | [central verde](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/49912596199); [R3 PASS/verde](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/49914345914) | Não se aplica | Exemplos sintéticos, não Release de produto. [PR #4](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/pull/4): bancada de atualização real; execução depende das Releases. |
| 1 | [JOGO-Amor-explosivo](https://github.com/douglascorreacavasso/JOGO-Amor-explosivo) | Excluído | — | — | — | — | Jogo, fora do escopo. |
| 2 | [Backrooms_experimento](https://github.com/douglascorreacavasso/Backrooms_experimento) | Excluído | — | — | — | — | Jogo, fora do escopo. |
| 3 | [bim-v2-console](https://github.com/douglascorreacavasso/bim-v2-console) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 4 | [MEGA-SENA](https://github.com/douglascorreacavasso/MEGA-SENA) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 5 | [MANDALA-MATRIZ-NUMERO](https://github.com/douglascorreacavasso/MANDALA-MATRIZ-NUMERO) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 6 | [MANDALAS](https://github.com/douglascorreacavasso/MANDALAS) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 7 | [BAIXAR-VIDEOS](https://github.com/douglascorreacavasso/BAIXAR-VIDEOS) | próprio (desktop/extensão; proposta) | A verificar | — | Não testado neste padrão | Sem Release localizada | Extensão com instalador .NET e desktop V6 com iniciador próprio; não misturar as identidades. Verificar seleção/ativação do navegador e permanência dos dados. |
| 8 | [NERAEL-V21-EXECUTOR](https://github.com/douglascorreacavasso/NERAEL-V21-EXECUTOR) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 9 | [SupertrunfoOffline](https://github.com/douglascorreacavasso/SupertrunfoOffline) | Excluído | — | — | — | — | Jogo, fora do escopo. |
| 10 | [ORIGAMI](https://github.com/douglascorreacavasso/ORIGAMI) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 11 | [Studio-XODO](https://github.com/douglascorreacavasso/Studio-XODO) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 12 | [XOD-](https://github.com/douglascorreacavasso/XOD-) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 13 | [Neurobica](https://github.com/douglascorreacavasso/Neurobica) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 14 | [nerael-jogo-esferas](https://github.com/douglascorreacavasso/nerael-jogo-esferas) | Excluído | — | — | — | — | Jogo, fora do escopo. |
| 15 | [NexSQL](https://github.com/douglascorreacavasso/NexSQL) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 16 | [EMOTION](https://github.com/douglascorreacavasso/EMOTION) | próprio (Go/Electron; proposta) | 1.0.1 | — | Não testado neste padrão | Sem Release localizada | Installer próprio já gera runtime offline; diretório versionado e dados em APPDATA. Exige prova de migração e desinstalação sem duplicar. |
| 17 | [CCS---CRIA-CHAT-STUDIO-V12.3](https://github.com/douglascorreacavasso/CCS---CRIA-CHAT-STUDIO-V12.3) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 18 | [ARTEZAO](https://github.com/douglascorreacavasso/ARTEZAO) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 19 | [TARO](https://github.com/douglascorreacavasso/TARO) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 20 | [ASTRAL](https://github.com/douglascorreacavasso/ASTRAL) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 21 | [Mesa3D](https://github.com/douglascorreacavasso/Mesa3D) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 22 | [ESCRIBA](https://github.com/douglascorreacavasso/ESCRIBA) | próprio (Inno; proposta) | 2.4.24 | — | Não testado neste padrão | [v2.4.24-windows existente](https://github.com/douglascorreacavasso/ESCRIBA/releases/tag/v2.4.24-windows) | Manter AppId GUID original, manifesto incremental e acervo; só acrescentar atualização. Tag histórica com sufixo -windows; não sobrescrever. |
| 23 | [F-brica-de-Receitas](https://github.com/douglascorreacavasso/F-brica-de-Receitas) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 24 | [F-brica-de-Regras](https://github.com/douglascorreacavasso/F-brica-de-Regras) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 25 | [Fabrica_Metacognicao](https://github.com/douglascorreacavasso/Fabrica_Metacognicao) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 26 | [LABORATORIO_ESOTERICO](https://github.com/douglascorreacavasso/LABORATORIO_ESOTERICO) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 27 | [FABRICA_DE_FORMULAS](https://github.com/douglascorreacavasso/FABRICA_DE_FORMULAS) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 28 | [MRC](https://github.com/douglascorreacavasso/MRC) | próprio (Inno) | 0.1.13 | [2](https://github.com/douglascorreacavasso/MRC/pull/2) | [PASS/verde — 62 testes](https://github.com/douglascorreacavasso/MRC/actions/runs/49914081952) | Não publicada | Main avançou 13 commits desde bundle; adaptado sem Program.cs. Exe anterior preservado até Release oficial. Upgrade real 0.1.3 → 0.1.13 aprovado; aguarda aprovação de merge. |
| 29 | [BIM---o-Jarvis](https://github.com/douglascorreacavasso/BIM---o-Jarvis) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 30 | [CIS](https://github.com/douglascorreacavasso/CIS) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 31 | [SCAN3D](https://github.com/douglascorreacavasso/SCAN3D) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 32 | [Feiti-o-Guiado](https://github.com/douglascorreacavasso/Feiti-o-Guiado) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 33 | [HEM---HIPNOSE-E-MEDITACAO](https://github.com/douglascorreacavasso/HEM---HIPNOSE-E-MEDITACAO) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 34 | [S3D---Simula-3D](https://github.com/douglascorreacavasso/S3D---Simula-3D) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 35 | [ROBOFICINA](https://github.com/douglascorreacavasso/ROBOFICINA) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 36 | [OS---OLHA-SONAR](https://github.com/douglascorreacavasso/OS---OLHA-SONAR) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 37 | [ORFEU](https://github.com/douglascorreacavasso/ORFEU) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 38 | [OTA](https://github.com/douglascorreacavasso/OTA) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 39 | [OCROTA](https://github.com/douglascorreacavasso/OCROTA) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 40 | [Pesquisador](https://github.com/douglascorreacavasso/Pesquisador) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 41 | [BOLSA-DE-VALORES](https://github.com/douglascorreacavasso/BOLSA-DE-VALORES) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 42 | [CMP---Conexao-multi-plataformas](https://github.com/douglascorreacavasso/CMP---Conexao-multi-plataformas) | python | 1.0.0 | [1](https://github.com/douglascorreacavasso/CMP---Conexao-multi-plataformas/pull/1) | [PASS/verde](https://github.com/douglascorreacavasso/CMP---Conexao-multi-plataformas/actions/runs/49913559750) | Pendente | Processo ficou aberto 20s; título de janela vazio; thread não daemon adia atualização. Aprovação necessária; revalidação R3: [PASS/verde](https://github.com/douglascorreacavasso/CMP---Conexao-multi-plataformas/actions/runs/49914824562). |
| 43 | [RIP---replica-imagem-programas](https://github.com/douglascorreacavasso/RIP---replica-imagem-programas) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 44 | [VA---Vendedor-Assistente](https://github.com/douglascorreacavasso/VA---Vendedor-Assistente) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 45 | [MCRF---padr-es-de-dados-menores](https://github.com/douglascorreacavasso/MCRF---padr-es-de-dados-menores) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 46 | [VID-A-criar-v-deos](https://github.com/douglascorreacavasso/VID-A-criar-v-deos) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 47 | [PLAYER---criar-jogos](https://github.com/douglascorreacavasso/PLAYER---criar-jogos) | python (proposto) | A verificar | — | Não testado | — | Entrada PROGRAMA_V1/desktop.py, servidor HTTP local e web; dados em PROGRAMA_V1/dados e SAIDA; thread daemon=False. Sem Release localizada. Proteger dados mutáveis no upgrade. |
| 48 | [New-API](https://github.com/douglascorreacavasso/New-API) | web | 1.0.0 | [1](https://github.com/douglascorreacavasso/New-API/pull/1) | [PASS/verde R3](https://github.com/douglascorreacavasso/New-API/actions/runs/49914795712) | Pendente | Falha anterior corrigida e reteste aprovado. Aguarda autorização de merge. Protótipo, não API funcional. Piloto do upgrade real. |
| 49 | [Marketron](https://github.com/douglascorreacavasso/Marketron) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 50 | [CAIN_Lab](https://github.com/douglascorreacavasso/CAIN_Lab) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 51 | [GRAVA-TELA](https://github.com/douglascorreacavasso/GRAVA-TELA) | python | 1.0.0 | [1](https://github.com/douglascorreacavasso/GRAVA-TELA/pull/1) | [PASS/verde](https://github.com/douglascorreacavasso/GRAVA-TELA/actions/runs/49913531899) | Pendente | Abriu GravadorPro; ffmpeg externo; aprovação necessária. Revalidação R3: [PASS/verde](https://github.com/douglascorreacavasso/GRAVA-TELA/actions/runs/49914810321). |
| 52 | [Studio-Games](https://github.com/douglascorreacavasso/Studio-Games) | pronto (proposto) | 0.4.0 (package.json) | — | Não testado | — | Electron-builder/NSIS próprio (br.com.douglas.studiogames); sem Release localizada. Aproveitar build e preservar identidade/migração. Não empacotar vitrine como produto. |
| 53 | [PREG-O](https://github.com/douglascorreacavasso/PREG-O) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 54 | [-Arquiteto-Infinity](https://github.com/douglascorreacavasso/-Arquiteto-Infinity) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 55 | [CAIN---Autotelic](https://github.com/douglascorreacavasso/CAIN---Autotelic) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 56 | [VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |
| 57 | [RIP-STUDIO-Planejamento-da-arquitetura-unificada](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada) | A verificar | — | — | Não testado | — | Aguardando fase 2 e auditoria de elegibilidade. |

## Critério de liberação

CI Windows verde, `resultado.txt` com `PASS:` e Release com SHA-256 e evidências. Fumaça não prova todas as funções. Testar atualização real antes de expandir. Sem assinatura digital; dependências externas não embutidas automaticamente. Manter histórico, não sobrescrever Release e não alterar código de produto para empacotar.

## Preparação do primeiro lote (sem implantação antecipada)

A inspeção de estrutura e Releases de Studio-Games, PLAYER, ESCRIBA, EMOTION e BAIXAR-VIDEOS foi realizada diretamente no GitHub. As escolhas acima são propostas técnicas, não código implantado. O primeiro lote só é aberto depois do teste entre Releases oficiais do New-API. A bancada de prova independente está no PR #4; sua execução real não é substituída pelo autoteste.
