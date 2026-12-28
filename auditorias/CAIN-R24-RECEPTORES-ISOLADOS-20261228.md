# CAIN Studio R24 — integração desacoplada de receptores

2026-12-28 · checkpoint incremental, não relatório de conclusão.

## Contrato de integração

- Cada receptor possui uma instância lógica própria do CAIN, com base inicial versionada e verificável. A conexão é por contrato tipado e adaptador de domínio, não por fusão da base do receptor com a do CAIN.
- Identidade do receptor e do projeto deve particionar estado, memória, grafo, feedback, recibos e parâmetros aprendidos. Não copiar dados particulares de outros projetos, nem fundir pesos de modelos.
- Conectar o CAIN à função de domínio real; uma tela ou botão genérico não é integração suficiente. Onde for útil, oferecer geração concreta aleatória e direcionada, que consulta o inventário do receptor, explora lacunas e sintetiza um artefato civil inédito com utilidade validada. Onde o analisador já existe (por exemplo, ESCRIBA), não adicionar botão: executar métodos normais primeiro e, quando eles se esgotarem sem atingir o critério mensurável, invocar CAIN para combinar estratégias novas, não enumeradas individualmente no código. Comparar com o inventário de soluções anteriores, validar novidade e utilidade no receptor, salvar a estratégia aprovada no catálogo de métodos do programa e o resultado/feedback na experiência CAIN isolada. Não substituir fatos, símbolos, transcrições ou resultados reais por sugestões geradas. O fluxo padrão e fallback permanecem operáveis sem CAIN.
- Separar base imutável de experiência local. Feedback real, ligado a recibo de validação, deve ser persistido e sobreviver à reabertura. Desduplicar de forma durável e rejeitar recibos fora do receptor/projeto. Não permitir que avanço, rejeição ou aprendizado de outro receptor contamine a instância.
- R24 é planejamento simbólico com macros adaptativas condicionadas a evidência. R17 contém grafo de transições com acertos/erros e memória de habilidades. Integrar os módulos efetivamente necessários, conservar o manifesto e distinguir aprendizado de grafo, memória/política e treino de redes neurais. A presença de um motor ou arquivo isolado não comprova treino/ganho de desempenho.
- Qualquer proposta deve passar verificação independente do domínio (p.ex. invariantes, transições, testes de compilação, simulador ou critérios de qualidade). Comparar com a baseline a igual orçamento; resultado negativo mantém fallback e histórico, sem promover automaticamente.
- A validação de versão exige testes de interface/entrada real, negativos, isolamento entre receptores/projetos, persistência após reabertura, preservação da versão e dos dados anteriores, commit verificável, CI e prova de atualização local quando já houver instalação. Repositórios com fonte incompleta permanecem bloqueados; não criar substitutos fictícios.

## Critérios de estado

1. Inventário e versão base confirmados.
2. Candidato com integração funcional e testes de desenvolvimento.
3. Candidato publicado (commit/PR e CI) — não equivale a release instalada.
4. Instalação validada / atualização incremental verificada, com prova de preservação; se não existe instalação anterior, registrar não aplicável.
5. Isolamento e aprendizagem no receptor demonstrados por recibos reais e testes. Um resultado de preferências/grafo não equivale a treino neural; usar critérios separados.

## Prova de referência do grafo

Usando o módulo `R17/motores/grafo_aprendizado.js` do pacote R24, teste unitário isolado em memória verificou 6/6 condições: dois eventos distintos (um acerto e um erro), repetição idempotente de recibo, reabertura lógica, probabilidades 2/3 e 1/3, primeira sugestão consistente com feedback e segundo perfil sem eventos. Este resultado comprova apenas o comportamento do módulo em fixture, não substitui teste do adaptador de cada programa.

## Primeira atualização de acompanhamento

Inventário histórico: 66 receptores, 17 com recibos de integração/instalação escopados (não implicam treino neural ou integração completa do novo contrato), um candidato com instalação bloqueada, um item em inventário e 47 pendentes. A matriz passa por revalidação das versões e do isolamento.

- S3D: [PR 1](https://github.com/douglascorreacavasso/S3D---Simula-3D/pull/1), candidato 0.1.0 experimental, CI Windows aprovado. 36 contextos: busca padrão 20/21 alcançáveis e 42 alternativas válidas; R24 18/21 e 37, sem alternativas inválidas. Busca padrão preservada. Instalação física anterior não identificada. Integração de grafo em desenvolvimento.
- ESCRIBA, CCS, MRCF, ASTRAL e motores OCR/visão: integração em desenvolvimento; não declarar concluídos até emissão dos recibos finais.
- MIMESIS: fonte integral indisponível; não há integração homologada.

### Atualização de escopo às 11h07
Geração criativa deve resolver problemas com novas combinações, não apenas renomear ou selecionar uma opção conhecida. Os testes de integração distinguirão fluxo normal suficiente de fluxo normal esgotado, proposta inédita de duplicata, candidato válido de inválido e persistência isolada após reabertura. S3D 0.1.1 acrescentou grafo real em PR 1 (commit b6260de5e8b7a48f363f6d8a81ff3659090c4f33; CI PR aprovado). A integração de geração de experimentos inéditos segue em teste. OCROTA PR 3 publicado com versão inicial, revisão do fluxo normal ainda em desenvolvimento.

## Checkpoint 11h18 — primeiro lote

| Receptor | Versão e resultado | Evidência |
|---|---|---|
| CCS | 0.12.21+CAIN.R24.1, atualização incremental física verificada 40/40 SHA; 20+20+23 testes, perfil/launcher preservados; abertura normal pendente | [PR 1](https://github.com/douglascorreacavasso/CCS---CRIA-CHAT-STUDIO-V12.3/pull/1), fc31916661df478a7adddbd253e2aed969634e40 |
| ASTRAL | 5.7.2, instalação registrada, 376/376 SHA, 340 arquivos de perfil preservados, duas QA 23/23, desafio novo composto e fallback após métodos conhecidos; abertura normal pendente | [PR 1](https://github.com/douglascorreacavasso/ASTRAL/pull/1), a1b89843e581e15e076c9e2976c603699a8baa5b, CI 52312365606 |
| MRCF | 1.2.1, instalação física e QA entrypoint, 146/146 payload, 109/109 backup, 2/2 dados; 23 gates e três novos desenhos prospectivos em controles sintéticos. Nenhum nulo replicado; sem alegação preditiva | [PR 1](https://github.com/douglascorreacavasso/MCRF---padr-es-de-dados-menores/pull/1), código 0e7e89ec49aeb3ac6792a6c84293561b2029f278, CI 52312545930 |
| S3D | 0.1.2 publicado, 27/27 CAIN, 15014/15014 regressões simulador, 18 receitas verificadas; integração de geração e fallback de analogia exclusivamente virtual; sem instalação anterior localizada | [PR 1](https://github.com/douglascorreacavasso/S3D---Simula-3D/pull/1), 1ec079dee0e5e2f92fa086744fdcb61b03897ddf, CI 52312340560/52312354058 |
| OCROTA | candidato documental: fallback após falha OCR normal, busca de combinações, 2/3 holdout exato vs 0/3 nativo, um abstido, 11/11 testes + launcher, grafo separado. Sem instalação identificada | [PR 3](https://github.com/douglascorreacavasso/OCROTA/pull/3), 3de4a869b5800ea44adf513f60e412d51ccf55af, CI 52312668719/52312679665 |
| ESCRIBA | 2.5.3 candidato fonte 13/13, 4/4 casos de recorte com IoU 1, sem botão extra. Pacote QA 1171/1171; smoke positivo congelado bloqueado pela guarda de CPU/RAM, produção 2.5.2 preservada | [branch candidata](https://github.com/douglascorreacavasso/ESCRIBA/tree/candidate/escriba-cain-r24-2.5.3), 35ceb38c5935333b4feb306cf5bcbd3d16ec82da |
| MOTRIZ | bancada R24 pura: seis receitas diferentes, 126/126 verificações independentes e 72/72 executor real, grafo persistente 3/3; novidade apenas contra os pais auditados, não toda biblioteca. Instalação 0.4.2 intacta | [candidato no mesmo repositório](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/tree/candidate/motriz-r24-geracao-tipificada-20261228), 25e8f014e4336a912d742c1745b0e9643e1d17aa |

Os resultados são de planejamento/grafo e testes funcionais; não certificam rede neural profunda, aprendizagem de pesos ou vantagem universal. O acompanhamento continua em lotes, sem alterar versões estáveis não homologadas.

## Checkpoint 11h26 — novas versões e candidatos

- ESCRIBA 2.5.3 instalado e verificado, 1.171 arquivos e 93 suplementares preservados, backup 1.231 arquivos, 3 feedbacks anteriores e preferências intactos. EXE e instalador publicados na [branch candidata](https://github.com/douglascorreacavasso/ESCRIBA/tree/candidate/escriba-cain-r24-2.5.3) commit c567abf597d0fb3e1b1a02dfa9d89a1a5604b22a. Testes frios 9/9, quentes 9/9, 13/13 fonte e 30/30 regressão. A extração existente aciona CAIN somente quando método normal falha; não atribui identidade aos símbolos. CI da revisão final pendente.
- EMOTION 1.0.1+CAIN R24.1 atualizado incrementalmente (7 arquivos web + marca, 167/167 arquivos de perfil, 75 arquivos host e executável preservados). Avatar sintético, 9/9 testes, Edge duas dimensões, três receitas novas por dimensão, feedback e reabertura. [PR 1](https://github.com/douglascorreacavasso/EMOTION/pull/1) código d2f36a7aa8d618846d44ccb5692e6a0e08579f75, CI 52314123818/52314124081/52314248929/52314249013 verdes, head docs 035e81b1f79c03f8c1fab1c28cc636b143002330. Janela de produção não aberta por guarda de recursos.
- CCS CI push 52314343599 e PR 52314354489 verdes, head 422950eb5324156e76957cc2da5a012035320932, alteração apenas de workflow após versão física.
- Pesquisador de Marketing 0.5.1 [PR 1](https://github.com/douglascorreacavasso/Pesquisador-de-Marketing/pull/1) ca06631e337337c3dfc45eff29e5a673f280a4dd, 16/16 e três hipóteses combinadas; UI Tkinter 3/3, CLI real, CI 52313961917/52314121684/52314122376 verdes. Sem instalação anterior identificada.
- Criador de Conteúdo de Marketing 0.4.1 [PR 2](https://github.com/douglascorreacavasso/Criador-de-Conte-do-de-Marketing/pull/2) 9feec9988288e8737aaa50bd2047772941c0d919, 15/15, UI Tkinter 3/3, novo rascunho conserva três fatos confirmados, CI 52314015219/52314116928/52314117459 verdes. Sem publicação externa ou instalação anterior.
- Analista de Marketing 0.7.1 [PR 1](https://github.com/douglascorreacavasso/Analista-de-Marketing/pull/1) 910395df61aab16721addc276a8440109977106e, 57/57 e CLI: quatro alternativas de pareamento com contagens completas, sem conclusão causal. CI testes e UI verdes, build instalador pendente. Sem instalação anterior.
- VID&A 1.1 [PR 1](https://github.com/douglascorreacavasso/VID-A-criar-v-deos/pull/1) 5e33189d313a2c845caa37fad7fc0926cc2c8c23, 14/14 e contrato, render MP4 mudo sintético, fallback de variantes WFC, feedback e grafo local; CI push 52314345029 e PR 52314383564 verdes, instalação anterior não localizada.
- NexSQL 39.0.2 [PR 1](https://github.com/douglascorreacavasso/NexSQL/pull/1) 6c1cef5ffd18d8af5576e478e138a31109e3fa21, 21/21 HTTP, três composições SELECT puramente agregadas em esquema de teste, oráculo SQLite real, interface Edge e 500.000 ciclos de regressão. Sem execução SQL profissional nem acesso ao banco do usuário; CI instalador pendente. Sem instalação anterior identificada.

Total desta rodada: cinco atualizações físicas verificadas (CCS, ASTRAL, MRCF, ESCRIBA, EMOTION); demais são candidatos ou fontes publicadas sem instalação preexistente. As 17 integrações históricas continuam sujeitas à verificação do contrato mais recente. Não somar como treino neural validado.

## Checkpoint 11h35 — motor neural real e novas frentes

O pacote R24 inclui em R17/laboratory.js a rede original 8→8→1, com treino cumulativo protegido e validação fixa. A [prova candidata do adaptador por receptor](https://github.com/douglascorreacavasso/CAIN-Studio/tree/candidate/r24-receptor-neural-isolado-20261228), commit 94f299f068b27d83efbbb7d73a960721530d90f5, utiliza as funções originais, recibos de validação independente e dimensões próprias, não pesos do host ou descritores físicos incompatíveis. Fixture sintética: 240 treino, 60 validação fixa, 200 teste independente, BCE 0,693584→0,137847; treino contraditório candidato 0,471817 foi rejeitado, peso anterior e validação preservados. Perfil B zero amostras. Não equivale a treino de cada domínio. O próximo passe exige descritores de domínio e rótulos reais; abaixo do limite de evidência permanece cold-start, sem alegar ganho.

- ESCRIBA release [v2.5.3-windows](https://github.com/douglascorreacavasso/ESCRIBA/releases/tag/v2.5.3-windows) publicada, CI 52314737847 green, PR1 aberto.
- NexSQL CI 52314608888/52314608748 verdes, candidato 39.0.2, instalador 28.665.724 bytes SHA 37bab17fc7fa9b774edc9d26d7bd38f5f8bb5dd78b78d43b3fae04b99a694306.
- MOTRIZ [PR 2](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/pull/2) 38b99dd34b43f7ff04e3f3153fce4027921ea4ee, integração candidata da operação existente: aleatório e dirigido, pacote .motor, validação 6×12 =72/72 e 17/17 gates, CI 52316045885 verde. Não instalado: estrutura de versões e experiências precisa ser reconciliada antes de substituir a versão física. O catálogo de fixture CI é diferente do catálogo físico. Não criar duplicata de repositório.
- Pesquisador [PR1](https://github.com/douglascorreacavasso/Pesquisador/pull/1) 93351c555a65c9957a66a90b0e630a0bad7d4834, 13/13 + CLI, dois novos planos de revisão local após lacunas, não nova consulta externa; CI 52315342361/52315357870 verdes, sem instalação anterior.
- HEUREKA 1.0.1 [PR2](https://github.com/douglascorreacavasso/HEUREKA-Motor-de-Descoberta-Cient-fica/pull/2) 3fb8160203ba4d666bcb5ad65f3b6b890128532e, 69 OK/3 opcionais pulados; teste prospectivo sintético 31/31 contraexemplos linear→0/31 candidato, RMSE 0,6339969→1,02e-15, controle negativo não alterou seleção. Não ganho universal, CI em curso.
- Marketron 1.2.1 [PR1](https://github.com/douglascorreacavasso/Marketron/pull/1) a6e14e6147e327eaab2402e23afe34b33f822e16, M04 após 5 repetições, ficha/QA nova com 7/7 campos confirmados, Jaccard 0,454545 abaixo do limite 0,8; 3/3 CAIN e 20 variantes factuais, sem publicação externa. EXE portátil original preservado até prova de equivalência, CI em curso.
- GÊNESIS V0.7+CAIN R24-virtual.1 [PR1](https://github.com/douglascorreacavasso/G-NESIS-Motor-de-Evolu-o-Criativa/pull/1) 17f5f5be7a0635dbacc31675267292f553cc982d, núcleo parcial original recuperado; 5/5 testes, 12 holdout (2 nativos preservados, 10 fallback válidos), simulador 2D virtual, CI em curso. Sem instalação e sem alegar Studio integral.
- ORIGAMI permanece aberto na versão 0.1.1; candidato 0.1.2 anterior R19 e instalação bloqueada. Não interromper o programa.
