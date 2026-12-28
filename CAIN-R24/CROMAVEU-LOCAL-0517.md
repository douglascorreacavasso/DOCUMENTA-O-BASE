# CROMAVÉU Studio 0.51.7 — CAIN R24 (bancada local, não promovida)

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