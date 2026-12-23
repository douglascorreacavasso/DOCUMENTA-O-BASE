# PRISMA Render Studio • R1 — interface antes da lógica

Projeto autoral, nome aprovado. Design próprio, ícone SVG original, paleta escura menta/violeta. Abra index.html localmente; não requer servidor, instalação ou rede. 11 mesas, navegação por hash, rascunhos de fila/presets e ajustes em memória, visual comparativo com divisor interativo. Nenhuma leitura de mídia, renderização 3D, conversão, monitoramento CPU/GPU ou cache real em R1. A ilustração vetorial da cúpula, a onda e a timeline são intencionalmente rotuladas como demonstrações. Botões de engine desabilitados; métricas não inventadas.

## Mapeamento funcional (referências, não clones de ativos)

| Mesa | Referência funcional | Escopo R1 |
|---|---|---|
| 01 Fila de render | Media Encoder (fila/exportações) | adicionar/remover rascunhos |
| 02 Entrada e formatos | Media Encoder (origens/watch folder) | categorias e importador desabilitado |
| 03 Presets e exportação | Media Encoder (preset browser, formato e saída) | busca/aplicação de perfil em rascunho |
| 04 Composição USD | MoonRay RDL2/HdMoonRay e viewer | viewport ilustrativo, hierarquia e AOV planejado |
| 05 Materiais/luz/cor | MoonRay render outputs | inspector e sliders em memória |
| 06 Vídeo/áudio | Media Encoder export settings | timeline e áudio ilustrativos; ajustes |
| 07 CPU/GPU | MoonRay exec_modes e Flamenco tipos de job | estado inativo e escolha de preferência |
| 08 Comparação A/B | PRISMA + RIP Vision | divisor interativo SVG/CSS; sem métrica de motor |
| 09 Recuperação/cache | Flamenco storage/logs | caminho em rascunho, sem acesso ao disco |
| 10 Integrações | ecossistema autoral | contratos futuros explicitamente pendentes |
| 11 Mapa/revisão RIP | RIP | mapa e revisão; teste externo do núcleo, não GUI |

Referências oficiais consultadas:
- [Adobe Media Encoder UI](https://helpx.adobe.com/media-encoder/desktop/encoding-quick-start-and-basics/overview-media-encoder-user-interface.html), [presets](https://helpx.adobe.com/media-encoder/desktop/encoding-quick-start-and-basics/using-preset-browser.html), [export settings](https://helpx.adobe.com/media-encoder/desktop/encoding-and-exporting/export-settings-reference.html).
- [MoonRay CLI](https://docs.openmoonray.org/user-reference/tools/moonray/), [viewer interativo](https://docs.openmoonray.org/user-reference/tools/moonray-gui/), [HdMoonRay](https://docs.openmoonray.org/user-reference/tools/hydra/commands/), [AOV](https://docs.openmoonray.org/user-reference/how-to-guides/render-outputs/), [exec modes](https://docs.openmoonray.org/user-reference/execution-modes/). Não presumir GPU total: XPU é modo heterogêneo e depende de suporte.
- [Flamenco job types](https://flamenco.blender.org/usage/job-types/), [manager storage](https://flamenco.blender.org/usage/manager-configuration/). Não embarcar código, ativos ou marcas de terceiros.

## Prova real visual
Edge headless existente no Windows, perfil temporário isolado E: (encerrado e limpo), viewport desktop 1440×900 e mobile emulado 390×844. 11/11 rotas por viewport sem overflow horizontal, 4 checks de interação, zero pageerrors e zero requests HTTP/HTTPS observados. Não é homologação física mobile nem instalador. Capturas individuais e prancha em evidencias/. Teste qa.py usa Playwright disponível e Edge existente; não instalar dependências. Criar pastas evidencias/ e temp/ no workspace próprio antes de rodar; executar a partir de local E isolado. Não sobrescrever perfil de usuário.

## Revisão RIP real (não semântica)
Módulos autorais RIP em [commit 8b74e8c3](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/commit/8b74e8c33a05f88784a0b7b96b4f7013e79345a5): src/core/vision.js blob 2fafb5e07df58e223b8156b339b66bd8823cde7a, advanced.js 726a99f6c3d311a5d7942a9b8fa6975a043488af, core.js 31e11a6c05346b9ee18c15709e33dcf18715f675, verificados bytes Git. Escrito adaptador de teste review.cjs, use cópia local pinada dos três módulos no mesmo diretório e a.rgba de screenshot 08 reduzido por PIL a 720×450 RGBA. RIP Vision.diff (limiar 30) e Advanced.mergeRegions: identidade 0; patch sintético 40×20 exatamente 800 pixels/bbox; 1 célula normalizada sugerida e 0 duplicatas; incompatibilidades rejeitadas. Isso demonstra fluxo de revisão visual de uma referência de PRISMA, não identidade semântica, extração automática de funcionalidades nem merge de código.

R2 deverá ligar um executor autorizado isolado com validação e estado real, sem modificar design R1 nem prometer formatos não testados. Nenhum instalador, hardware, projeto pessoal ou arquivo de terceiros foi acessado.
