# Checklist visual — janelas dos programas próprios Windows
Fechamento 25/12/2026 (trabalho continuado). Recorte de instalações/atalhos realmente identificados e candidatos auditados. Não equivale ao inventário de 98 projetos ou ao checklist neural; não é uma homologação funcional completa dos programas.

**Resultado: 14 correções locais de moldura concluídas e documentadas; 2 instalações observadas já sem barra nativa.** Candidatos e bloqueios abaixo não contam como instalação corrigida. A correção é visual: remover a faixa externa branca/controles nativos redundantes, integrar controles à interface e arredondar quando suportado. Não se alterou a lógica de negócio, motores, redes neurais ou dados de usuários como parte desta auditoria.

## A — Correções instaladas (14/14 neste recorte)
| ID | Aplicativo | Resultado confirmado | Código/prova publicada |
|---|---|---|---|
| A01 | ORFEU 1.0.16 | Janela/ícone integrados e atalho principal atualizado | [5f65be96](https://github.com/douglascorreacavasso/ORFEU/commit/5f65be969899aa3a9f741e5e808e9905614c9c28) |
| A02 | ROBOFICINA | Moldura nativa integrada, teste sintético isolado | [d6dcbad0](https://github.com/douglascorreacavasso/ROBOFICINA/commit/d6dcbad0c5464c366dddb33431c702126c2b32e5) |
| A03 | EMOTION | Moldura Electron integrada; menu preservado | [7b5c4b81](https://github.com/douglascorreacavasso/EMOTION/commit/7b5c4b812febd8f0163d0e0765299042ade23de8) |
| A04 | MRC | Moldura integrada, testes e rollback documentados | [90c1d7ac](https://github.com/douglascorreacavasso/MRC/commit/90c1d7ac1538bf11471f61eb16f502709a122f82) |
| A05 | MRCF | Moldura integrada, testes e rollback documentados | [fa249024](https://github.com/douglascorreacavasso/MCRF---padr-es-de-dados-menores/commit/fa24902472bd55149001caf191a773b6ce2149a8) |
| A06 | CCS 0.12.21 | Bootstrap real com janela integrada | [af2277db](https://github.com/douglascorreacavasso/CCS---CRIA-CHAT-STUDIO-V12.3/commit/af2277db1cd222a633a321d90abd18d5927cfe25) |
| A07 | FOTON 0.10.0 | Moldura integrada instalada | [74a70882](https://github.com/douglascorreacavasso/FOTON-Studio-Est-dio-de-Efeitos-e-Mimetismo-Fotogr-fico/commit/74a708829b1eb89c208819f38711cac106e4c732) |
| A08 | PLAYER 5.45.4 | Moldura integrada no executável real | [63195e2e](https://github.com/douglascorreacavasso/PLAYER---criar-jogos/commit/63195e2eed622b1573d7be369a97a8b7727c9058) |
| A09 | HEM | 12/12 candidato + 12/12 instalado | [82c285b8](https://github.com/douglascorreacavasso/HEM---HIPNOSE-E-MEDITACAO/commit/82c285b86557b4bd1dcb38f76e0ee74a53f5fab8) |
| A10 | PONTE normal | EXE GUI corrigido, teste isolado e backup exato | [8187feaa](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/8187feaacbc331a8ea8a9482107d91367eba3135) |
| A11 | Marketron | 12/12 candidato + 12/12 instalado | [7c0b11d1](https://github.com/douglascorreacavasso/Marketron/commit/7c0b11d185b127394697de8ddb3fd7350500c51e) |
| A12 | Arquiteto Infinity | 14/14 QA de moldura instalada, saída 0 | [705ea17](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/tree/candidate/window-shell-r2-20261225/experimentos/window-shell-r2), [Base](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/5054fb28089efdf829faf604b819414f9f8984a3) |
| A13 | Neurobica | 14/14 QA de moldura instalada, saída 0 | [fbf20ae](https://github.com/douglascorreacavasso/neurobica/tree/candidate/window-shell-r2-20261225/experimentos/window-shell-r2), [Base](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/94373cd601754594e4a5513049102ec7eb85be71) |
| A14 | ASTRAL | EXE instalado corrigido de forma estreita; 24/24 testes sintéticos empacotados | [294a8f6](https://github.com/douglascorreacavasso/ASTRAL/tree/294a8f65e2cec9d99856703347e052253642f58e/experimentos/ui-frameless-r2-20261225), [Base](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/72a8436c98a75f49cea3c979a1a80292a495263a) |

Os números de testes não são intercambiáveis entre programas: alguns são do shell sintético, outros do executável instalado; os respectivos relatórios delimitam os casos. Não implicam testes de todas as funções do aplicativo. A10 é PONTE normal, não PONTE Público.

## B — Já frameless, preservados (2)
| ID | Aplicativo | Evidência |
|---|---|---|
| B01 | RIP Studio | Janela previamente integrada observada. Não exigiu correção. |
| B02 | BIM R19 | Instância ativa com janela integrada. Não exigiu correção. |

## C — Candidatos e instalações preservadas, não contar como concluídas
| ID | Aplicativo/versão | Estado e condição |
|---|---|---|
| C01 | ESCRIBA R6 | 45 de 48 pontos de conteúdo; 3 modais essenciais permanecem intencionalmente nativos. Build candidato concluído; teste congelado e instalação pendentes pois original aberto. EXE SHA-256 1b08b1ddc730b2c4cc06ff445ef1932ed5dd6e1dcf58a5931aa7ccbd7490a92c. [Own](https://github.com/douglascorreacavasso/ESCRIBA/commit/245dabcc96c39244fcd5f79bf707db60e3675554), [Base](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/ae8fcbc5b4c5426257d79e35163ee11e36864e8c). |
| C02 | CAIN Studio | Candidato EXE congelado passou prova própria; original aberto, não substituir. [d94fedb4](https://github.com/douglascorreacavasso/CAIN-Studio/commit/d94fedb4eb6d806dd092470c9539baf019e39fe0) |
| C03 | MOTRIZ 0.4 | Candidato somente fonte, não instalado. |
| C04 | MOTRIZ Fusão 0.5.1 | Dois EXEs, sem atalho independente e launcher não abre GUI autonomamente; fonte de shell independente não confirmada. Não mudar. |
| C05 | PONTE Público | Fonte não corresponde à versão instalada; manter. |
| C06 | CIS | Host opcional isolado, não substitui o original sem equivalência. [51677897](https://github.com/douglascorreacavasso/CIS/commit/51677897c0bd232d7c75d264ae011b5a8b354abd) |
| C07 | TARÔ | Host Edge/Chrome --app confirmado por fonte; original preservado. [Auditoria](https://github.com/douglascorreacavasso/TARO/blob/cd9b680315fdb77ed24e986fe56e1bb32dc66514/docs/AUDITORIA-JANELA-20261225.md). |
| C08 | XODO | Host Edge/Chrome com perfil próprio; migração pode perder localStorage/IndexedDB. Original preservado; sem ler/migrar perfil. [Own](https://github.com/douglascorreacavasso/XOD-/blob/c9c1e341b862d671ef14ed666f8e47901f29b98b/experimentos/frameless-storage-risk-20261225/README.md), [Base](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/17d99dd669cfea41aa7eb6f5102e487b30a2dd39/programas/XODO/Frameless-Storage-Audit-20261225/README.md). |
| C09 | Mesa3D | Host candidato com correção causal dos aliases winreg; 8/8 controles em fixture sintética real (HWND próprio, região arredondada, maximizar/restaurar/minimizar/fechar, resize, evento). Arrastar físico e backend/perfil real não homologados; não substituir atalhos. [Own](https://github.com/douglascorreacavasso/Mesa3D/tree/2fb52f0cc3379447ef417f0c5031026e9eb879b1/experimentos/frameless-shell-20261225), [Base](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/17d99dd669cfea41aa7eb6f5102e487b30a2dd39/programas/Mesa3D/Frameless-Shell-20261225/README.md). |
| C10 | ORIGAMI | Instância ativa; preservar. |
| C11 | Artezao | Instalação identificada, fonte correspondente não localizada; não sobrescrever. |

## D — Instalação ainda não confirmada, não contar como instalada
- D01 New API; D02 GRAVA-TELA; D03 BAIXAR-VIDEOS; D04 Pesquisador. Não se conclui ausência absoluta: ausência de destino verificável neste levantamento. Não alterar pasta/candidato como substituto de uma instalação.
- D05 NERAEL: escopo protegido, fora de alteração. Nenhuma inspeção ou migração desse programa.
- D06 Versões históricas: separadas das ativas, sem promoção por engano. Inclui atalho BIM 0.1.0 histórico, não aberto; outros arquivos e pastas de versões antigas não constituem instalações homologadas.

## Critérios para retomar
1. Identificar versão ativa e fonte exata, verificar que o original está fechado.
2. Fazer backup verificável e prova de restauração, validar controles e área de conteúdo no candidato isolado; preservar modais essenciais e dados.
3. Não migrar perfis de navegador ou substituir host se não houver equivalência comprovada de estado/backend, nem iniciar processos de produção sem autorização apropriada.
4. Aplicar somente alterações de shell comprovadas, testar o destino e documentar em repositório próprio + DOCUMENTAÇÃO BASE. Manter versões históricas separadas e não contar a mesma instalação duas vezes.

Este consolidado agrega as provas de auditoria anteriores; não executou novas aplicações, não alterou instalações e não inclui caminhos privados, conteúdo de usuário ou credenciais. Cada commit citado define o escopo de sua prova. Não há denominador confiável para porcentagem de todos os programas do portfólio, portanto o resultado 14+2 não representa 100% dos 98 registros.
