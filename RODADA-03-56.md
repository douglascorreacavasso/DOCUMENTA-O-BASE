# Rodada 03 — verificações e melhorias reais (15/12/2026)

Escopo: 56 repositórios canônicos, PTSA e Protocolo Universal. Leitura de árvore recursiva main e referências locais dos index; todos os retornos de árvore sem truncamento. Verificação estática, não execução de navegador ou instalação. Não foram verificados links externos, CSS/JS dinâmico, arquivos não rastreados ou todas as subpáginas. A expressão inicial também capturou data-src e templates; as ocorrências indicadas foram revistas sem alteração indevida.

- 56/56 árvores consultadas; 55 index na raiz; BIM Console usa geração de build.
- 10 repositórios com 15 arquivos de extensão EXE na raiz durante a coleta inicial (12 repositórios e 17 arquivos após os dois novos EXEs, sem contar mudanças concorrentes) (inclui iniciadores, duplicações, arquiteturas e binários bloqueados para distribuição). Presença nominal não significa instalador válido, aprovado ou único.
- 5 projetos receberam alterações de código/testes ou empacotamento nesta rodada. Amor Explosivo, NexSQL e TARÔ integrados à main; Infinity e Marketron permanecem em branches de validação. Dois novos instaladores reais na raiz: NexSQL (27.234.312 bytes) e TARÔ (30.864.362 bytes), ambos candidatos Windows x64 testados em CI. A reorganização interna de ambos ainda não é integral.
- 51 restantes receberam somente inspeção estática nesta rodada. Não contar isso como melhoria funcional individual.
- Não houve execução de operações externas, hardware, alterações do cérebro canônico, ou bancos reais. A atualização da cópia local deve ser feita pelo pull.

| Nº | Projeto | INDEX fonte na raiz | EXE nominal na raiz | Resultado desta rodada |
|---:|---|---|---|---|
| 1 | [JOGO-Amor-explosivo](https://github.com/douglascorreacavasso/JOGO-Amor-explosivo) | Localizado | Não localizado | [Correção integrada à main](https://github.com/douglascorreacavasso/JOGO-Amor-explosivo/commit/54110d8649b01830801bdf39e98301a2abbbebfe). Backup mais avançado preservado; falha de quota impede apagar; modos isolados. [CI aprovada](https://github.com/douglascorreacavasso/JOGO-Amor-explosivo/actions/runs/49486742336): 3.100 cenários de saves, dois testes de modos e regressões novas, zero falhas. Simulação Node, não navegador físico. |
| 2 | [Backrooms_experimento](https://github.com/douglascorreacavasso/Backrooms_experimento) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 3 | [bim-v2-console](https://github.com/douglascorreacavasso/bim-v2-console) | Gerado no build | Não localizado | Sem index fonte; gerado pelo build. Não alterar sem teste. |
| 4 | [MEGA-SENA](https://github.com/douglascorreacavasso/MEGA-SENA) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 5 | [MANDALA-MATRIZ-NUMERO](https://github.com/douglascorreacavasso/MANDALA-MATRIZ-NUMERO) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 6 | [MANDALAS](https://github.com/douglascorreacavasso/MANDALAS) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 7 | [BAIXAR-VIDEOS](https://github.com/douglascorreacavasso/BAIXAR-VIDEOS) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 8 | [NERAEL-V21-EXECUTOR](https://github.com/douglascorreacavasso/NERAEL-V21-EXECUTOR) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 9 | [SupertrunfoOffline](https://github.com/douglascorreacavasso/SupertrunfoOffline) | Localizado | Não localizado | Expressões de template JS não são arquivos estáticos. |
| 10 | [ORIGAMI](https://github.com/douglascorreacavasso/ORIGAMI) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 11 | [Studio-XODO](https://github.com/douglascorreacavasso/Studio-XODO) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 12 | [XOD-](https://github.com/douglascorreacavasso/XOD-) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 13 | [Neurobica](https://github.com/douglascorreacavasso/Neurobica) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 14 | [nerael-jogo-esferas](https://github.com/douglascorreacavasso/nerael-jogo-esferas) | Localizado | Não localizado | data-src de recursos lógicos; não confundir com src. |
| 15 | [NexSQL](https://github.com/douglascorreacavasso/NexSQL) | Localizado | Instalar_Windows.exe (novo, candidato CI) | [Branch instalador](https://github.com/douglascorreacavasso/NexSQL/tree/ptsa/instalador-nexsql-20261215). Inno Setup, atualização/reparo, autoteste do EXE (interface e bloqueio de SQL profissional), fixture de cofre canonicalizada. [Regressão existente aprovada](https://github.com/douglascorreacavasso/NexSQL/actions/runs/49486567945); [CI instalador](https://github.com/douglascorreacavasso/NexSQL/actions/runs/49486568118) aprovada. [Integração main](https://github.com/douglascorreacavasso/NexSQL/commit/6fd118297b4b2f0591a0cb0e9ef017d683fb4065), EXE 27.234.312 bytes, SHA-256 em release.json. INDEX aponta ao EXE. GUI, migração real e rollback integral não homologados. |
| 16 | [EMOTION](https://github.com/douglascorreacavasso/EMOTION) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 17 | [CCS---CRIA-CHAT-STUDIO-V12.3](https://github.com/douglascorreacavasso/CCS---CRIA-CHAT-STUDIO-V12.3) | Localizado | INICIAR.exe + INICIAR-ARM64.exe | Inspeção estática; sem modificação funcional nesta rodada. |
| 18 | [ARTEZAO](https://github.com/douglascorreacavasso/ARTEZAO) | Localizado | Artezao.exe + Artezao-corrigido.exe | base href ./web/; os sete alvos existem nessa pasta. |
| 19 | [TARO](https://github.com/douglascorreacavasso/TARO) | Localizado | Instalar_Windows.exe (novo, candidato CI) | [Branch instalador](https://github.com/douglascorreacavasso/TARO/tree/ptsa/instalador-taro-20261215). Corrigido caminho do servidor para diretório temporário PyInstaller no Windows. [Primeira bateria nativa aprovada](https://github.com/douglascorreacavasso/TARO/actions/runs/49486135537): instalação/upgrade/reparo/HTTP/desinstalação/fixture. Nova integração web, bundle/cache e UTF-8 aprovada [49486817151](https://github.com/douglascorreacavasso/TARO/actions/runs/49486817151). [Integração main](https://github.com/douglascorreacavasso/TARO/commit/8e759436977ca941a61be134d65b3fcfbad0f02b), EXE 30.864.362 bytes; botão da edição web aponta ao mesmo EXE. GUI/mobile físicos, rollback e migração real não homologados. |
| 20 | [ASTRAL](https://github.com/douglascorreacavasso/ASTRAL) | Localizado | 4 EXEs ASTRAL | Inspeção estática; sem modificação funcional nesta rodada. |
| 21 | [Mesa3D](https://github.com/douglascorreacavasso/Mesa3D) | Localizado | Mesa3D.exe | Inspeção estática; sem modificação funcional nesta rodada. |
| 22 | [ESCRIBA](https://github.com/douglascorreacavasso/ESCRIBA) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 23 | [F-brica-de-Receitas](https://github.com/douglascorreacavasso/F-brica-de-Receitas) | Localizado | FabricaReceitas-Setup-Windows-x64.exe (release hold) | Inspeção estática; sem modificação funcional nesta rodada. |
| 24 | [F-brica-de-Regras](https://github.com/douglascorreacavasso/F-brica-de-Regras) | Localizado | Instalar_Windows.exe | Inspeção estática; sem modificação funcional nesta rodada. |
| 25 | [Fabrica_Metacognicao](https://github.com/douglascorreacavasso/Fabrica_Metacognicao) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 26 | [LABORATORIO_ESOTERICO](https://github.com/douglascorreacavasso/LABORATORIO_ESOTERICO) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 27 | [FABRICA_DE_FORMULAS](https://github.com/douglascorreacavasso/FABRICA_DE_FORMULAS) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 28 | [MRC](https://github.com/douglascorreacavasso/MRC) | Localizado | Instalar_Windows.exe | Inspeção estática; sem modificação funcional nesta rodada. |
| 29 | [BIM---o-Jarvis](https://github.com/douglascorreacavasso/BIM---o-Jarvis) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 30 | [CIS](https://github.com/douglascorreacavasso/CIS) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 31 | [SCAN3D](https://github.com/douglascorreacavasso/SCAN3D) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 32 | [Feiti-o-Guiado](https://github.com/douglascorreacavasso/Feiti-o-Guiado) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 33 | [HEM---HIPNOSE-E-MEDITACAO](https://github.com/douglascorreacavasso/HEM---HIPNOSE-E-MEDITACAO) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 34 | [S3D---Simula-3D](https://github.com/douglascorreacavasso/S3D---Simula-3D) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 35 | [ROBOFICINA](https://github.com/douglascorreacavasso/ROBOFICINA) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 36 | [OS---OLHA-SONAR](https://github.com/douglascorreacavasso/OS---OLHA-SONAR) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 37 | [ORFEU](https://github.com/douglascorreacavasso/ORFEU) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 38 | [OTA](https://github.com/douglascorreacavasso/OTA) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 39 | [OCROTA](https://github.com/douglascorreacavasso/OCROTA) | Localizado | Instalar_Windows.exe | Inspeção estática; sem modificação funcional nesta rodada. |
| 40 | [Pesquisador](https://github.com/douglascorreacavasso/Pesquisador) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 41 | [BOLSA-DE-VALORES](https://github.com/douglascorreacavasso/BOLSA-DE-VALORES) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 42 | [CMP---Conexao-multi-plataformas](https://github.com/douglascorreacavasso/CMP---Conexao-multi-plataformas) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 43 | [RIP---replica-imagem-programas](https://github.com/douglascorreacavasso/RIP---replica-imagem-programas) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 44 | [VA---Vendedor-Assistente](https://github.com/douglascorreacavasso/VA---Vendedor-Assistente) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 45 | [MCRF---padr-es-de-dados-menores](https://github.com/douglascorreacavasso/MCRF---padr-es-de-dados-menores) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 46 | [VID-A-criar-v-deos](https://github.com/douglascorreacavasso/VID-A-criar-v-deos) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 47 | [PLAYER---criar-jogos](https://github.com/douglascorreacavasso/PLAYER---criar-jogos) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 48 | [New-API](https://github.com/douglascorreacavasso/New-API) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 49 | [Marketron](https://github.com/douglascorreacavasso/Marketron) | Localizado | Não localizado | [Adequação Marketron](atualizacoes/2026-12-15/49%20-%20Marketron%20-%20PTSA.md): 53 arquivos realocados, 128 preservados na migração; 125 testes, Node e autoteste aprovados; candidato Windows em validação. |
| 50 | [CAIN_Lab](https://github.com/douglascorreacavasso/CAIN_Lab) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 51 | [GRAVA-TELA](https://github.com/douglascorreacavasso/GRAVA-TELA) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 52 | [Studio-Games](https://github.com/douglascorreacavasso/Studio-Games) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 53 | [PREG-O](https://github.com/douglascorreacavasso/PREG-O) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |
| 54 | [-Arquiteto-Infinity](https://github.com/douglascorreacavasso/-Arquiteto-Infinity) | Localizado | ArquitetoInfinity-Setup.exe | [Branch reorganização](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/tree/ptsa/estrutura-infinity-20261215). Conexões SQLite de evidência fechadas explicitamente e teste de fechamento; CI Linux aprovada (49486053497). Windows anterior falhou por timeout da fila de 50 projetos, após eliminar erros de arquivos bloqueados. Limite do teste aumentado de 20 a 90 s, todas asserções mantidas; não é prova de ganho de desempenho. [Nova CI](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/actions/runs/49486881328) em execução. |
| 55 | [CAIN---Autotelic](https://github.com/douglascorreacavasso/CAIN---Autotelic) | Localizado | Instalar_Windows.exe | Inspeção estática; sem modificação funcional nesta rodada. |
| 56 | [VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes) | Localizado | Não localizado | Inspeção estática; sem modificação funcional nesta rodada. |

## Critério de promoção

Reorganizações, instaladores e correções funcionais só são integrados após suas respectivas validações. Candidatos não assinados, dependências opcionais, máquinas físicas, migrações reais de versões e rollback permanecem sujeitos à revisão. Uma CI Linux verde não substitui a instalação Windows. A mudança de limite de espera de teste não significa que o produto foi acelerado.
