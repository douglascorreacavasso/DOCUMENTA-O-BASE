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
