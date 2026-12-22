# PERSUAS V0.1 — Laboratório de Qualidade Editorial

Primeira reconstrução independente para Douglas Corrêa Cavasso. Não substitui a V0.6. O aplicativo roda no Windows via Python/Tk, sem servidor, telemetria, análise de pessoas, segmentação, otimização de conversão ou publicação.

## Abrir no Windows
Na pasta local do PERSUAS, no PowerShell:

    py -3.14 -B persuas.py

Abra **Cadastro agregado → Carregar 8 lotes sintéticos** para experimentar. O banco padrão é `dados-locais/persuas.sqlite`, criado apenas ao executar o programa na nova pasta. Para garantir uma base separada, informe `--db` em um caminho novo. A interface normal depende de Python com Tk e SQLite. A geração das fixtures usa Pillow, e o teste de captura usa Pillow e pywin32; não são necessários para as sete mesas de uso. Nenhum instalador foi empacotado ou homologado.

## As sete mesas validadas

1. **Painel:** situação de lotes, auditorias e ajuda HTML local.
2. **Cadastro agregado:** importação idempotente de JSON estrito e pacote sintético. Sem pessoas, conteúdo cru ou métricas de engajamento.
3. **Comparação A/B:** somente conformidade editorial em lotes com medição A e B; diferença de taxas e faixa ilustrativa de 95% pelo método Wilson/Newcombe para braços independentes. Não use a faixa como inferência se os itens estiverem pareados ou autocorrelacionados, nem como prova causal.
4. **Revisão HTML / texto:** contagens estruturais de idioma declarado, título, IDs duplicados, links internos quebrados, saltos de cabeçalho e atributo alternativo ausente; inspeção de texto UTF-8 sem salvar o conteúdo. Não carrega URLs, executa scripts ou certifica acessibilidade.
5. **Grafo de evidências:** lote → verificação técnica, com estado de revisão separado.
6. **Calibração:** estima taxa de conformidade β suavizada por métrica, com referência global, reserva independente por lote e abstenção quando falta suporte. Feedback humano confirma ou retira medição da calibração; dados autorizados não sintéticos só participam após confirmação explícita. Nunca altera o checklist.
7. **Exportar e desfazer:** exportação JSON, backup SQLite reaberto em teste, arquivo/restauração lógica dos lotes, sem exclusão física. Export/backup não sobrescrevem arquivos existentes. Para recuperação integral de arquivo, feche o programa e abra uma cópia do backup com `--db`; não sobrescreva o original.

Não há equivalência comprovada com as 27 telas anteriores. Esta fase implementa sete mesas novas, não uma migração visual do legado; as 20 restantes não foram reconstruídas nem validadas. Também faltam validação manual com usuário, testes de DPI/acessibilidade, análise A/B pareada ou por conglomerado, e instalador/atualizador. Validações experimentais no ambiente Windows local não significam homologação de distribuição.

## Resultados reproduzíveis

    py -3.14 -B prova_persuas.py
    py -3.14 -B prova_persuas.py --gui
    py -3.14 -B persuas.py --checklist web/index.html
    py -3.14 -B persuas.py --texto fixtures/editorial-exemplo.txt

Windows: **9/9 regressões e 7/7 mesas acionadas em janela Tk real**. Diálogos de arquivos nas verificações GUI usam caminhos sintéticos injetados; não são homologação manual dos seletores. Foram obtidas duas capturas reais da janela de teste, sem captura de tela do desktop. A/B: A 142/183, B 158/183, +8,74 pontos percentuais no exemplo construído. Calibração em 3 lotes de reserva, 276 itens: Brier global 0,23484 e por métrica 0,19939; abstenção em três métricas sem suporte. O gerador cria diferenças entre métricas, portanto esse ganho ilustra a mecânica e não comprova generalização. Sem ativação automática.

## Ferramentas auxiliares, provas locais

Provas opt-in e controladas; nenhuma é requisito do PERSUAS para abrir. As instalações e os grafos reais não foram modificados e não há rotinas autônomas que os acionem.

| Ferramenta | Execução local | Limite / correção técnica |
|---|---|---|
| HIP / RIP Alpha10 | Análise do botão da ajuda real: HTML linha 5 → handler JS linha 8 → função linha 1, status candidatos. Também validado previamente em fixture separada. | Consulta estática só HTML/JavaScript. Não dá suporte a Tk/Python e não valida execução, DOM renderizado ou causa visual. Próximo: parser Tk/AST offline com recusa explícita de controles dinâmicos. |
| CIS | Comparador nativo: 0,00% no igual, 5,8521% após remover bloco da fixture PNG; diário nativo isolado com 3 eventos. | A fixture PNG é desenhada programaticamente e não é uma das capturas da GUI. Comparação requer alinhamento; não usar como oráculo de geometria. Próximo: padronizar captura, tolerâncias e revisão. |
| MRC | Função estatística nativa em 290 linhas de descoberta/190 de reserva independentes; regra sintética apareceu primeiro, 85,71% no subconjunto contra 51,05% na reserva. | API interna, associação construída, sem causalidade nem alteração de banco. Para integração contínua, estabilizar fachada tabular e revisar dependência entre linhas. |
| MNEMOS | Backend SGD nativo, 180 exemplos sintéticos (60 treino, 60 retenção, 60 recentes); rótulos de saída 0 e 1, SQLite temporário. | Não comprova ganho técnico de produção, deriva/transferência no PERSUAS ou promoção de checkpoint real. |
| MOTRIZ | Scanner incremental em micro-repo e banco descartável: 1 JS analisado, depois 0 e 1 reuso; o original ficou idêntico. | HTML não é elegível pelo índice atual. Não executou motores importados nem leu banco real; não aumentou acervo de produção. |
| Captura | Na primeira tentativa, `getcolors(150)` retornou `None` para imagens com muitas cores; a verificação de captura foi corrigida e as duas janelas renderizadas foram salvas e inspecionadas. | PrintWindow captura apenas o HWND da aplicação de prova; não recolhe o desktop. |

`prova_auxiliares.py` reproduz CIS, MRC e MNEMOS mediante argumento de fonte local confiável. Para HIP ou MOTRIZ, use os runners oficiais da cópia verificada do ambiente e **somente** fontes de teste autorizadas. Não copiar bases, tokens nem artefatos pessoais para este projeto ou para o GitHub.
