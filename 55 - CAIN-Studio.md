# 55 — CAIN Studio · documentação técnica individual

> **Identidade oficial (24/12/2026):** CAIN Studio — [CAIN-Studio](https://github.com/douglascorreacavasso/CAIN-Studio), ID 1497137136, antigo CAIN---Autotelic (Autotelic/Alpha14). Em desenvolvimento. O [CAIN](https://github.com/douglascorreacavasso/CAIN), ID 1495803565, antigo CAIN_Lab/CAIN Lab, é o projeto original encerrado. Os dois permanecem independentes; não transferir evidências, pesos ou históricos.

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/55%20-%20CAIN%20Autotelic/D55-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20CAIN%20Autotelic.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [55 - CAIN Autotelic](imagens-dos-programas/55%20-%20CAIN%20Autotelic/LEIA-ME.md) · 0 imagens.

**Idealização:** Douglas Corrêa Cavasso | **Revisão:** 14/12/2026 | **Versão observada:** 0.1.0
[Repositório oficial](https://github.com/douglascorreacavasso/CAIN-Studio) · [CAIN — projeto original encerrado](https://github.com/douglascorreacavasso/CAIN)

## 1. Finalidade e identidade
Laboratório independente para estudar criação autônoma em universo virtual delimitado. O agente gera metas internas a partir de estados observados e tenta modificá-los por operações elementares, registrando consequências. O observador fornece imagens, avaliações positivas/negativas e incentivo para continuar; não prescreve objetos ou roteiros. Não confundir com CAIN (antigo CAIN Lab) (invenção funcional e ferramentas declarativas), nem com uma implementação integral de pesquisa científica ou consciência artificial.

## 2. Arquitetura e contratos
| Componente | Arquivo | Responsabilidade |
|---|---|---|
| Interface | lab.html / style.css | Controles, área de visualização, indicadores e registro |
| Controlador | app.js | Eventos, desenho Canvas 2D com projeção ortográfica de coordenadas 3D, persistência |
| Motor | core.js | Estado, operações válidas, metas, escolha de ações, física aproximada, aprendizagem |
| Janela local | desktop.py | Servidor HTTP 127.0.0.1:8765 e pywebview |
| Bancada | test_core.js | Invariantes, comparação experimental, restauração e limites |

Entrada: seed, imagem opcional, feedback +/- e comandos do observador. Estado: dimensões e gravidade da sala, corpos com id/tipo/XYZ/raio/tonalidade, meta, histórico, modelo por classe de ação, estatísticas. Saída: universo projetado, relatórios na interface e sessão JSON. Não há API de rede para o agente, geração de código, atuadores reais ou acesso ao sistema operacional.

## 3. Fluxograma do ciclo
```mermaid
flowchart TD
 A[Universo vazio ou sessão restaurada] --> B[Observar nove descritores]
 B --> C{Meta inexistente, concluída ou expirada?}
 C -- Sim --> D[Mutar descritor de estado observado]
 C -- Não --> E[Gerar 12 ações candidatas]
 D --> E
 E --> F{Modo}
 F -- Controle aleatório --> G[Primeira candidata]
 F -- Autotélico --> H[Explorar ou pontuar ações]
 H --> I[Selecionar ação]
 G --> J[Validar capacidade, paredes e distância]
 I --> J
 J -- Inválida --> K[Registrar bloqueio sem alterar geometria]
 J -- Válida --> L[Aplicar ação atômica]
 K --> M[Relaxamento gravitacional]
 L --> M
 M --> N[Observar estado e registrar resultado]
 N --> O[Atualizar modelo somente no modo de aprendizagem]
 O --> P[Atualizar indicadores e persistir sessão]
 P --> B
 Q[Imagem / feedback / Mais] --> H
 R[Borracha do observador] --> B
```

## 4. Motor matemático
O vetor de observação possui nove dimensões normalizadas: quantidade, ocupação, diversidade dos quatro tipos, dispersão, tonalidade, altura, escala, extensão média da sala e gravidade. Distância entre meta e estado: raiz da média dos quadrados das diferenças. Metas são mutações de um descritor do estado atual ou de um estado arquivado; trocadas após 45 ciclos ou quando a melhor distância fica abaixo de 0,035.

O motor conhece esfera, cubo, anel e pirâmide. Operações: materializar, copiar, editar posição/raio/cor/tipo, retirar, ajustar dimensão e gravidade. A classe de ação considera operação, atributo e sinal da mudança. No modo autotélico, com 32% de exploração aleatória, a seleção escolhe a primeira candidata; nos demais casos compara doze candidatas por progresso previsto (peso 4), novidade (0,8), incerteza (0,25), sucesso (0,15), preferência (0,12) e semelhança com características de estímulo (0,14). O modelo aprende efeitos médios e sucesso por classe; não treina rede neural de visão nem inventa novas operações executáveis.

Restrições: máximo 96 corpos, raio entre 0,18 e 1,2, dimensões integrais entre 8 e 24 unidades, gravidade 0–12. Cada corpo precisa permanecer contido na sala. Colisões são rejeitadas se distância entre centros for inferior à soma dos raios mais 0,035. A física de queda faz relaxamento discreto conservador por busca de deslocamento válido, não dinâmica de corpos rígidos. O desenho é esquemático: oclusão na projeção não implica interpenetração.

## 5. Telas e controles (levantamento do HTML e JS)
| Área | Controle / informação | Efeito |
|---|---|---|
| Cabeçalho | Pausado / explorando | Indica execução |
| Universo | Iniciar/Pausar, Avançar ciclo | Executa continuamente ou um passo |
| Universo | Borracha | Retira objeto clicado, sem limpeza automática |
| Universo | Centralizar, arraste e roda | Restaura câmera, gira e aproxima |
| Estímulos | Adicionar imagem | Reduz localmente a 16 × 16 pixels; deriva brilho, diversidade cromática e calor; limite 20 MB |
| Estímulos | Positivo / Negativo | Registra preferência sobre descritores atuais, não uma legenda semântica |
| Estímulos | Mais | Acrescenta 100 ciclos de exploração acelerada, acumulável até 500 |
| Universo | Gravidade / Ritmo | Ajusta gravidade e cadência |
| Universo | Autotélico / Controle aleatório | Altera política; pausa na troca |
| Cognição | Ciclos, objetos, aceitos, bloqueados, metas, relações | Exibe indicadores reais do estado |
| Experiência | Registro | Exibe eventos recentes e motivos de bloqueio |
| Sessão | Exportar JSON / Nova sessão | Exporta estado e inicia experimento novo |

**Capturas:** a interface real está em [lab.html](https://github.com/douglascorreacavasso/CAIN-Studio/blob/main/lab.html). Nenhum print real foi capturado ou localizado nesta rodada; não usar mockups como prova. Capturas necessárias: sala vazia, sessão em evolução, feedback por imagem, borracha, controle aleatório e exportação. Registrar commit, navegador, resolução, seed e ciclo, com dados fictícios/autorizados.

## 6. Instalação e uso
Baixar ZIP do repositório, extrair. Windows: INICIAR_WINDOWS.bat (Python 3, pywebview). Linux/macOS: Python 3 + pywebview, executar python desktop.py; pode exigir GTK/Qt. Alternativa de desenvolvimento: python -m http.server 8765 --bind 127.0.0.1 e abrir /lab.html. Não declarar instalador nativo homologado.

Iniciar uma nova sessão, manter modo autotélico, avançar um ciclo para verificar funcionamento; iniciar execução, fornecer imagem autorizada se desejado, usar feedback +/- sobre o estado atual e Mais; pausar antes de exportar. Para comparar com controle aleatório, usar sessões independentes com mesma seed e orçamento; a troca de modo na interface não isola os modelos automaticamente. Importação JSON ainda indisponível na interface.

## 7. Persistência, validação e limitações
Memória local via localStorage, com até 600 estados aceitos, 250 eventos, 100 feedbacks e 120 metas encerradas. O script test_core.js define 12.000 ciclos (2 modos × 3 seeds × 2.000), checagem de invariantes em cada ciclo, restauração determinística, capacidade sem expulsão automática, borracha, paredes e 150 passos de gravidade. **Teste lido, não executado nesta revisão documental.** Não há prova de superioridade sobre controle aleatório, transferência ou cognição geral.

Próxima evolução: modelos condicionais por contexto, composição declarativa de sequências validadas, transferência em diferentes salas, avaliação por sementes independentes e homologação visual/nativa. Manter liberdade de exploração dentro das regras e separação do CAIN original.

## 8. Evidências
README.md blob 143a800ffd87; lab.html 0a4e507889f1; core.js 841ebf17651d; app.js 70410c30d326; desktop.py ae2ad7113d2d; test_core.js 11e6d44e4b5a. Consultados em 14/12/2026. Documento central em Markdown para revisão; Word e capturas reais ainda pendentes.


## Atualização — V0.1.2 teste 3 (15/12/2026)
A documentação atual registra composição recursiva de operações declarativas e estabilização Windows nos testes 1 e 2. Teste 3: lote de exatamente 100 ciclos com pausa automática, painel da última operação realmente executada, ganhos quando medidos, motivo de rejeição, PNG do canvas e JSON de investigação. Proteção de sessão anterior, restauração validada, confirmação antes de substituição, cancelamento de imagem antiga em troca de sessão e separação de episódios quando o modo muda. Controle aleatório continua sem aprendizagem. Não interpretar descritores ou explicações operacionais como pensamentos, nem ciclos como prova de inteligência generalizada.
[Commit](https://github.com/douglascorreacavasso/CAIN-Studio/commit/b4eea960b0a68cf7a4a053273fdd4013e8ad5422) · [CI Windows teste 3 aprovada](https://github.com/douglascorreacavasso/CAIN-Studio/actions/runs/49462162748). Workflow gerou artefato Windows x64 e documentação informa captura real no Chromium; o conteúdo das capturas não foi inspecionado nesta consulta. Não se trata de homologação em máquina física do usuário.

## Atualização observada — V0.1.2 teste 8 (15/12/2026)
[Snapshot](https://github.com/douglascorreacavasso/CAIN-Studio/commit/e045de0f51d0c922c8856d6d24a1f042c69050da) · [README fixado](https://github.com/douglascorreacavasso/CAIN-Studio/blob/e045de0f51d0c922c8856d6d24a1f042c69050da/README.md). Testes 5–8: alimentação em lote e recibos, ativação/desativação e rastreio de influência, memória ativa de 48 operações e histórico de até 256, reteste em sandbox, percepção visual comparativa experimental e avaliação de transferência. O README registra 18.000 ciclos específicos para memória; não foram repetidos nesta revisão e não demonstram melhora global. Instalador anterior preservado até CI aprovada. [Histórico recente](atualizacoes/2026-12-15/revisao-integral/55%20-%20CAIN---Autotelic.md).

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 10

1. Concluir as rodadas 4 e 5 e promover a alpha. Por quê: branch candidata até aprovação
2. Grafo explícito do que foi aprendido entre gerações. Por quê: hoje só nos relatórios
3. Tela de comparação entre gerações. Por quê: ver evolução sem ler JSON
4. Tema claro/escuro
5. Capturas de tela atualizadas no README. Por quê: quem chega ao repositório não vê o programa
6. Acessibilidade: navegação por teclado, contraste e tamanho de fonte ajustável. Por quê: amplia quem consegue usar e evita retrabalho depois

### Da análise da estrutura do código

1. **Média.** Dividir laboratory.js (963 linhas) por experimento. Por quê: Concentra a maior parte da lógica.
2. **Média.** Quebrar as linhas muito longas do código. Por quê: São 124 linhas com mais de 300 letras; fica difícil ver o que mudou de uma versão para outra.
3. **Baixa.** Fixar as versões de requirements.txt e requirements-models.txt. Por quê: Nenhuma das 5 bibliotecas tem versão definida.


## Continuidade — 24/12/2026 (identidade confirmada)
[CAIN STUDIO — revisão candidata](atualizacoes/2026-12-24/rodada-candidatos/CAIN-STUDIO.md) identifica este CAIN Studio (antigo CAIN---Autotelic, Alpha14) como o projeto atual; o anterior CAIN (CAIN_Lab) é projeto distinto encerrado e resultados R15–R19 desse Lab não são resultados do Studio. Fonte correta retomada, sem alegar homologação da nova versão. Preservado texto anterior.

### Resultado próprio CAIN STUDIO — R1/R2, 24/12/2026
[Exploração R1](https://github.com/douglascorreacavasso/CAIN-Studio/commit/b1337e49caf7392376dca84856799ad219532e3c): 192 avaliações novas, 8 regressões, 9/9 blobs conferidos, rede reprovada no gate funcional 14/24 contra 15/24 em cada controle. [Diagnóstico R2](https://github.com/douglascorreacavasso/CAIN-Studio/commit/9a192b2e0752b8d54ad724af0dad09b4a8061a51): suporte 0/48 ambos, mediana queda 3,63157→1,94601 (-46,4%), mínimo 0,251549 ainda >0,25. Modo nativo “Novidade equilibrada” 400/400 ciclos com objetos vs161/400, sem atingir meta; não comprova criatividade funcional. CLI candidato, UI/EXE pendentes, default/pesos/instalação preservados. Fonte CAIN Studio, não CAIN encerrado.

## CAIN Studio R3 — distribuição de âncoras, 24/12/2026
[Código e provas R3, commit 6ca728d](https://github.com/douglascorreacavasso/CAIN-Studio/tree/6ca728d2d1d81090339674c7f262745325a64e9f/experimentos/studio-exploracao-r3). Protocolo congelado antes de execução: 8 mundos inéditos, 96 pares, 384 ensaios nominais/perturbados, mesmas geometrias/pins em quantidade/massas/rigidez; ranking por acesso geométrico às âncoras escolheu candidatos sem ensaio prévio. 15/15 arquivos relidos exatamente no GitHub. Controle 0/96; candidato 1/96 (um ganho, sem perdas de aprovação), apenas 1/8 sementes com melhora líquida. Mediana pior queda subiu 1,994959→2,309650 (+15,8%), 23 pares com melhora e 30 piores. Gate pré-fixado (≥10 aprovações, ganho≥8, melhora≥5 sementes) reprovado; sem promoção. Um fragmento seed 25330031 índice 7 passou em nominal/+10% (queda 1,871393→0,098815), preservado como evidência e não treino ativo. Próxima hipótese: estabilidade por restrições múltiplas/triangulação, sem retunar a reserva. Motor original, rede, pesos, dados e instalação preservados; não é homologação de criatividade geral ou de construção física. Não confundir este Studio com CAIN original (CAIN_Lab histórico).

## CAIN Studio R4 — multirrestrição, 24/12/2026
[Código e provas R4](https://github.com/douglascorreacavasso/CAIN-Studio/tree/34a820fd7ae85a5f1bc4bee5a693c0ac46d809fd/experimentos/studio-exploracao-r4); 17/17 arquivos relidos idênticos. Oito mundos inéditos, protocolo congelado, 96 trios pareados (576 ensaios primários, seis adicionais de arquivamento nativo excluídos do comparativo). A escolha original Alpha13: 6/96 robustos; B R3 caminhos mínimos: 6/96; C matriz axial de rigidez multirrestrição: 5/96, sem ganho novo e uma perda contra cada controle. Queda vertical mediana A=1,943592, B=2,138047, C=3,483970. Zero inválidos, oito fontes preservadas, 1.158 conjuntos geométricos examinados por cada B/C sem acessar resultado físico, 3 regressões solver. Gate pré-fixado reprovado, não promover. Preservados seis resultados robustos nativos (não alegar seis geometrias distintas), todos negativos e respectivos controles/rigs. Próxima hipótese deve abandonar ranking estático isolado em favor de busca iterativa por feedback físico com orçamento e controles pareados em novos mundos; não repetir esta reserva como teste novo. Nenhum peso, rede, versão ativa ou CAIN original modificado.

## CAIN Studio R5 — busca por feedback físico, 24/12/2026
[Código e provas R5](https://github.com/douglascorreacavasso/CAIN-Studio/tree/729a2aee3a3f760c5bdffaf5e663128b78a69614/experimentos/studio-exploracao-r5), 20/20 arquivos byte a byte conferidos. Protocolo congelado antes da execução e revalidado após smoke: 2 mundos dev, 8 holdout inéditos. 120 fragmentos, 2.478 chamadas reais do ensaio físico nativo (488 dev, 1.990 holdout). A original, B R4 escolha estática, C busca não adaptativa determinística, D busca vizinho do melhor ensaio nominal. C/D mesmos candidatos elegíveis, recibos de início e 455 ensaios nominais lógicos por braço no holdout (283 adicionais cada), orçamento equiparado e nenhum resultado +10%/+20% entra na seleção. Dev A=0, B=C=D=2/24; holdout A=3, B=C=D=8/96. Os oito robustos B/C/D coincidem (duas sementes), zero ganhos do feedback sobre o controle equiparado/R4, zero inválidos. Mediana pior queda 1,78208 / 2,40135 / 1,66941 / 1,68603 respectivamente. D melhora 2/96 e piora 5/96 quedas em relação a C; arranjo selecionado igual em 88/96, sequência igual em 52/96, fonte intacta em 10/10 mundos. Gate congelado reprovado; sem promoção, rede neural, alteração do motor/pesos ou instalação. Próximo passo: explorar a geração de fragmentos, topologia e composição de novo em orçamento equiparado, mantendo o objetivo e a carga de teste, nunca reciclar estas seeds como reserva. [Relatório específico](programas/CAIN-STUDIO/R5/README.md).

## CAIN Studio R6 — composição topológica por feedback, 24/12/2026
[Código e provas R6](https://github.com/douglascorreacavasso/CAIN-Studio/tree/73a5c65bfcbbf00168e6fd250bf469df940b4884/experimentos/studio-exploracao-r6), 22/22 arquivos conferidos byte a byte e auditoria independente dos recibos. 10 mundos inéditos livres, 120 fragmentos; 2.758 chamadas nativas (550 dev, 2.208 holdout). B/C mesmo pool, 671 ensaios nominais por braço na reserva; C compõe trocas de ligações previamente testadas, sem alterar âncoras, massas, posições, contagem de arestas e multiconjunto de rigidez/atuação. 96 casos reserva A=B=C 2/96 robustos; zero inválidos, zero ganho binário do feedback vs controle. Mediana pior queda A=1,767098 / B=1,185577 / C=1,337975. C testou 175 composições, selecionou 23, uma robusta. 2.345/2.400 ticks livres nativos com arestas; 2.059 assinaturas de graus distintas somadas por mundo, proxy de atividade nativa, não efeito R6 nem evidência de consciência. Gate congelado reprovado, preserve negativos e exemplo robusto, sem promover. Próxima hipótese: composição interfragmentos independentes, material e orçamento de ensaios equiparados, nova reserva. Nenhum peso, instalação, versão ativa ou CAIN original modificado.
[Relatório específico](programas/CAIN-STUDIO/R6/README.md).

## CAIN Studio R7 — composição entre fragmentos independentes, 24/12/2026
[Código e provas R7](https://github.com/douglascorreacavasso/CAIN-Studio/tree/a839856e0df5b865c08f6a17d3cf9ea832130e2a/experimentos/studio-exploracao-r7), 26/26 arquivos verificados byte a byte. Hipótese nova prospectiva: dois doadores de mundos independentes, receptor passivo e atuador de proposta nativa. Três braços aleatório B, heurístico H, feedback F de pool, material e orçamento idênticos (382 nominais/arm reserva, exatamente duas molas de comprimento nominal/rigidez iguais). 64/64 pares válidos na reserva (16 dev), zero abstenções/inválidos. Dupla função robusta (suporte e transferência cruzada) B=H=F 0/64; suporte 0/64. Métrica secundária de movimento cruzado ao receptor passivo B=59/64, H=61/64, F=63/64; 4 ganhos/0 perdas pareadas vs B e 2/0 vs H, sem provar superioridade independente da política. Mediana pior queda B=4,798856 H=4,851294 F=4,851294. Gate congelado reprovado, não promover. Total único: 2.814 chamadas L.functionalAssay (564 dev, 2.250 reserva), 2.394 ensaios cruzados de pares active/passive (480 dev, 1.914 reserva), medidas distintas. Cloud interrompeu após dois resumos; recuperador apenas de persistência reproduziu-os exatamente; repetição não contada. Fonte intacta, 4.657/4.800 ticks nativos livres com arestas e 4.046 assinaturas de graus somadas por mundo (proxy de atividade nativa, não efeito R7 nem consciência). Próximo passo: doador de suporte pré-qualificado, pose e ancoragem preservadas, composição realista com doador motor independente, custo/controles equiparados e nova reserva; medir abstenções e não relaxar critérios. Nenhum peso, instalação, versão estável ou CAIN original modificado.
[Relatório específico](programas/CAIN-STUDIO/R7/README.md).

## CAIN Studio R8 — suporte robusto e preservação, recuperação em 25/12/2026
[Código, protocolos, recibos e auditoria R8](https://github.com/douglascorreacavasso/CAIN-Studio/tree/493cd580105630fe5493f8c28c2b9f1444a7b745/experimentos/studio-exploracao-r8); 29/29 blobs conferidos. Execução original 24/12, sem reprocessamento. 2 mundos DEV: 48 propostas, 0 qualificadas, 4 abstenções; 12 mundos de reserva: 288 propostas, 6 suportes robustos, 4 selecionados em 2 mundos, 0 montagens compatíveis, 24 abstenções (20 sem suporte distinto, 4 sem motor associado), 0 pares. Gate mínimo 8 pares/4 mundos falhou; B/H/F não executados, nenhuma taxa de desempenho comparativo. 736 chamadas nativas únicas (96 DEV + 640 reserva); reutilizados 8/12 checkpoints de sementes da reserva. Auditoria recontada idêntica e sete hashes congelados conferidos. Reprovada por viabilidade. Preservar experiência negativa, não retunar reserva, instalação/main/pesos/CAIN original intactos. Próxima hipótese ainda não executada: disponibilidade conjunta de motor e suporte em DEV inédito, congelamento e nova reserva somente após gate de viabilidade.
[Relatório específico](programas/CAIN-STUDIO/R8/README.md).

## CAIN Studio R9 — descoberta conjunta, 25/12/2026 (DEV exclusivo)
[Provas R9](https://github.com/douglascorreacavasso/CAIN-Studio/tree/820f4b27ca9a83442b60f93e6f01a8fa236ed164/experimentos/studio-exploracao-r9), 20/20 arquivos conferidos SHA. 24 mundos inéditos em 12 pares, 288 propostas de suporte e 288 de motor; 3 suportes robustos distintos, 96 motores elegíveis, pool 24. C/J mesmo orçamento de 24 tentativas estáticas (24 únicas com cache); ambos 1 montagem em 1 mundo, 23 abstenções/24 vagas, gate mínimo 8/4 reprovado. Por braço 11 sem encaixe preservado e 12 sem motor ancorado. 1.182 chamadas nativas únicas recontadas de evidências (576+3+3+24+576), 12 checkpoints e 8 hashes congelados íntegros. Comparação funcional não executada, sem taxa de ganho ou reserva. Não promover, não retunar estes dados; CAIN original, main, pesos e instalação intactos. Próxima hipótese: descoberta nativa de fragmentos mais compactos, compatibilidade definida antes da geração e DEV inédito.
[Relatório específico](programas/CAIN-STUDIO/R9/README.md).

## CAIN Studio R10 — subgrafos compactos, 25/12/2026 (DEV exclusivo)
[Provas R10](https://github.com/douglascorreacavasso/CAIN-Studio/tree/502a4cc8c6577ac09e42d58aec03348fe7e6f2fd/experimentos/studio-exploracao-r10), 19/19 arquivos conferidos SHA. 12 pares/24 mundos novos; 288 propostas nativas, pool 2.950 subgrafos compactos, 1.660 chamadas físicas nativas (1.056 únicas compactas, orçamento lógico 576 por braço). Compatibilidade de caminhos J: 13 suportes robustos vs controle por hash C 2; 96 motores válidos cada. J 6 montagens em 4 mundos e 18 abstenções; C 2 em 2 mundos e 22 abstenções. J fez 48 tentativas estáticas e C 16, teto comum por mundo, diferença decorrente da disponibilidade de doadores. 64 combinações estáticas únicas. **Gate >=8 montagens em >=4 mundos por braço reprovado em ambos.** Sem avaliação de dupla função/retenção, sem holdout ou aprendizado neural comprovado. Não retunar e não promover. Auditoria independente de 12 checkpoints e 24 hashes de fontes, motor e CAIN original intactos.
[Relatório específico](programas/CAIN-STUDIO/R10/README.md).
