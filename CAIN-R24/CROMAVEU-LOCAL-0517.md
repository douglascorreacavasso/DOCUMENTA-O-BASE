# CROMAVÉU Studio 0.51.7 — CAIN R24 (bancada local e patch incremental verificado)

## Estado e escopo

A versão técnica instalada 0.51.7 possui CAIN R19 no modo criativo de layout: gate simbólico de três critérios e preferências explícitas do projeto. A revisão encontrou apenas o repositório independente do CCS, sem caminhos CROMAVÉU rastreados, e nenhum remote próprio CROMAVÉU identificado nos checkouts técnicos examinados. Não se criou repositório duplicado nem se publicou fonte local. O PR #18 de documentação permanece a referência deste registro.

A atividade de trabalhadores antigos não foi conclusiva para confirmar mineração atual. Nenhum processo foi interrompido, perfil/acervo/mineração/projeto privado aberto, nem instalação ou código original alterado. A versão 0.51.7 permanece preservada.

## Prova isolada

O planejador nativo (normal e CAIN R19) foi exercitado em projetos inteiramente sintéticos criados pelo host, com paleta padrão e conteúdo demonstrativo original. Quando o conjunto normal não contém duas propostas aprovadas, o CAIN R24 propõe composições de colunas, densidade e distribuição dos tokens de paleta (não gera uma nova paleta). O receptor verifica geometria em desktop/tablet/mobile, preservação textual, fonte mínima 9, contraste local texto/fundo >=4,5 e novidade de geometria/cor contra candidatos existentes e entre candidatos. São critérios técnicos parciais, não conformidade WCAG integral ou julgamento estético humano.

| Casos | Resultado |
|---|---|
| 21 fixtures (7 larguras × 3 segmentos) | Todos os 21 projetos sintéticos inalterados |
| 10 | Baseline suficiente, R24 não acionado |
| 5 (catálogo) | De uma proposta baseline aprovada para quatro novas aprovadas no filtro |
| 6 (larguras estreitas) | Abstenção |

Perfil separado da bancada: 44 recibos, 20 positivos e 24 negativos, grafo CAIN R17 e MLP original em cold start, oito descritores estruturais, snapshot reaberto exatamente e duplicata recusada. Nenhum treino, seleção por modelo neural, fusão de banco, aprovação estética ou promoção automática.

## Diff técnico e reversão

Preparou-se um payload exclusivamente aditivo de 37 arquivos para a bancada local, em cópia técnica isolada. Vinte módulos nativos do CROMAVÉU 0.51.7 e CAIN R19 tiveram seus SHA-256 conferidos antes e depois; nenhum arquivo original precisa ser substituído. Reexecução dos 21 casos e rollback de 37/37 arquivos novos em fixture foram aprovados, preservando todos os hashes originais e instalados.

A bancada emprega Node local e o planejador R24 publicado. Ainda não está ligada ao fluxo de interface/serviço instalado. Não se comprovou GUI nativa do novo modo nem equivalência de um futuro pacote. Não instalar/promover até definição do repositório canônico, confirmação da janela segura e QA nativa específica. Esta página registra apenas métricas e limites técnicos, sem fonte privada, credenciais, caminhos locais ou dados de usuários.
## Ligação candidata ao workflow existente — segunda etapa

O ponto técnico de integração foi confirmado: botão existente Criar com CAIN, workflow de pedido composicional e compositor nativo. O modo normal continua intacto. No modo criativo, regras originais e CAIN R19 são executados antes; caso menos de duas propostas distintas atendam aos filtros técnicos, o fallback R24 usa uma rota HTTP exclusivamente loopback com catálogo fixo de colunas/densidade/estilo. O corpo da chamada contém somente a identificação fixa do modo; não transmite nomes, texto, paleta, projeto ou referências. Origem estrangeira, campos adicionais e indisponibilidade do motor são recusados.

As alternativas R24 são materializadas pelo compositor nativo e avaliadas independentemente. O recibo segue associado à geometria/conteúdo da proposta, e é novamente conferido na validação e na aplicação; há seleção e aprovação explícitas, e uma tentativa de aplicação direta fora do workflow aprovado é recusada. Não altera a fonte na geração nem aplica automaticamente.

A matriz anterior de bancada usava altura 620 para explorar o compositor isolado, fora das alturas aceitas pelo contrato integral. Portanto não constituía prova de workflow. A nova matriz usa altura 640 aceita pelo host: 21/21 projetos válidos, 10 casos com alternativas existentes suficientes, 5 com fallback R24 e duas a três candidatas R24 aprovadas no filtro, 6 abstenções; todos imutáveis durante a geração. Dez provas do workflow real com servidor de fixture HTTP: caminho normal sem chamada R24, fallback, contrato de candidatas, aprovação humana, recibo adulterado recusado, aplicação e reversão em projeto sintético, tela estreita, falha do motor, origem e campos indevidos.

Diff técnico candidato separado da bancada anterior: cinco arquivos existentes alterados e 36 novos, backup de originais e rollback de 41/41 em fixture; 19 hashes dos módulos originais comparados com a instalação 0.51.7 intacta. Não é patch instalado. O servidor de fixture utiliza o handler real candidato, mas não inicia servidor/worker de mineração, GUI nativa ou dados reais. A integração de workflow está demonstrada nessa bancada; QA nativa e pacote/instalação ainda pendentes. A MLP cold-start permanece apenas no perfil sintético separado, sem treino e sem uso de perfil de produção. Sem repositório próprio identificado, nenhum código-fonte foi publicado nesta documentação.
## Atualização técnica autorizada — 28/12/2026

Depois de confirmação explícita da janela sem mineração ativa, o patch incremental do workflow R24 foi aplicado exclusivamente na instalação existente 0.51.7. Não se criou repositório duplicado nem se inventou uma versão de instalador integral. Os três trabalhadores antigos de QA foram preservados, sem encerramento. Não foram abertos dados de produção, workspace, perfil, projetos ou acervo.

- QA nativa em clone: launcher WebView2 byte-idêntico, perfil/workspace fixture, servidor loopback com handler candidato e sem iniciar minerador. Quatro provas: modo normal/R19 sem disparo R24, fallback com três artboards renderizados, seleção explícita/validação/aprovação/aplicação/reversão sintética, abstenção em tela estreita.
- Backup duplo dos cinco originais e rollback 41/41 em fixture. Patch aplicado com 41/41 SHA conferidos, 19/19 hashes técnicos protegidos (14 módulos base e 5 R19), launcher original intacto.
- QA nativa pós-patch usando os módulos efetivamente instalados no mesmo launcher clonado e outro workspace/perfil sintético: quatro provas aprovadas, encerramento normal; rota do entrypoint instalado conferida por análise de sintaxe. Nenhum teste iniciou o servidor real de mineração.
- A instalação 0.51.7 agora contém o fallback R24 ligado ao botão/workflow criativo. A MLP permanece em cold-start somente no perfil da bancada sintética separada, sem treino ou alegação de aprendizagem de produção. Não se afirma homologação de pacote integral, do perfil real ou de todos os usos do programa.

[Recibo sanitizado de implantação](CROMAVEU-LOCAL-0517-PROOF.json).