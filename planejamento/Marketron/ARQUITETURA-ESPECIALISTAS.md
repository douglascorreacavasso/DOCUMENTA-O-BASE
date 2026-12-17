# Marketron — arquitetura dos quatro especialistas independentes

**Revisão de desenho:** 16/12/2026. Especificações de desenvolvimento, não confirmação de aplicações prontas. O documento 49 (seção 45, desenho de 08/12/2026) contém o planejamento histórico e registra também uma variante de programa único. A direção ora definida é recuperar quatro especialistas independentes, com Marketron como gerente, sem duplicar ferramentas existentes e sem retirar os 21 motores atuais antes de regressão aprovada.

## Documentos individuais
- [01 — Pesquisador de Marketing](01-PESQUISADOR-DE-MARKETING.md)
- [02 — Criador de Conteúdo](02-CRIADOR-DE-CONTEUDO.md)
- [03 — Publicador](03-PUBLICADOR-DE-MARKETING.md)
- [04 — Analista de Marketing](04-ANALISTA-DE-MARKETING.md)

## Fronteiras
Marketron coordena objetivos, tarefas, aprovação e acompanhamento. VA é cadastro comercial mestre. Pesquisador de Marketing investiga técnicas externas e formula receitas; Criador produz materiais; Publicador controla fila e confirma entrega, utilizando CMP como transporte; Analista mede campanhas próprias e devolve evidência. Pesquisador geral, MRC/MCRF, OCROTA/OTA/CIS, IMAGINE, VID&A, ORFEU e New-API podem fornecer capacidades específicas mediante contratos comprovados. CCS atende clientes; não é o marketing. Nenhum auxiliar é obrigatório para operação local mínima. Wordflow/Warflow excluído conforme catálogo corrigido. Nomes comerciais próprios dos quatro ainda não definidos.

## Ciclo
VA (fatos) → Marketron (missão) → Pesquisador (ResearchPack/receitas) → Criador (CreativePack/variantes) → Marketron (aprovação) → Publicador (PublicationJob/DeliveryReceipt; CMP opcional) → Analista (AnalysisReport/RecipeFeedback) → Marketron + Pesquisador (nova hipótese e versão). Falha ou ausência de programa produz pendência/fallback, não confirmação fictícia.

## Contrato transversal V1 proposto
Envelope JSON UTF-8: schema_version, kind, message_id, correlation_id, producer, created_at (ISO 8601 com fuso), campaign_id, product_id, product_revision, parent_message_ids, payload, assets [{relative_path, sha256, media_type, license}], policy {offline, no_ai, no_paid}, state. Validação de campos, tipos, tamanho, versão compatível, caminhos e hashes. IDs de tarefa estáveis, log append-only, importação idempotente. Nunca embutir tokens ou comandos executáveis. Erros tipados: invalid_schema, missing_asset, hash_mismatch, approval_required, unavailable, policy_denied, uncertain_delivery. Transportes iniciais: pasta local e import/export manual; API loopback autenticada posteriormente com testes de contrato. Arquivos recebidos tratados como dados não confiáveis.

## Plano de integração e preservação
1. Inventariar os motores atuais: M01/M02/M03/M19, M04–M06, M07–M09/M12, M14–M18; preservar todos. Mapear lógica reaproveitável e testes, sem mover código antes de criar fronteiras de biblioteca e equivalência.
2. Construir Pesquisador primeiro (especialização de técnicas), depois Criador, Publicador e Analista; cada um executável isoladamente e com modo aula. O Analista e os contratos podem ser desenvolvidos em paralelo.
3. Integrar pelo formato de envelopes e simuladores, sem assumir APIs disponíveis. Validar circuito completo com dados fictícios e depois com produto real autorizado; não publicar nem gastar sem autorização.
4. Só substituir uma função interna do Marketron quando o especialista oferecer equivalência demonstrada e houver fallback local. Controlar releases, migrações, testes limpos, atualização/rollback e evidências.
5. Atualizar matriz de encerramento do Marketron: autonomia dos quatro, contratos, aprendizado, interface/instalação e fluxo ponta a ponta passam a ser requisitos explícitos. Não declarar 100% antes de homologação.

## Critérios comuns
Cada especialista: especificação, código, telas funcionais, banco, manual, modo aula, testes, instalador e evidência Windows. Cada contrato: teste produtor/consumidor, schema, erro, timeout, replay, versão incompatível. Aprendizado: armazenar evidência e revisão no programa responsável, não afirmar que uso automaticamente treina rede neural; aprendizado estatístico e regras versionadas são a base sem IA. Cada integração deve registrar capacidade, versão e política de custo/IA. Sem duplicação de catálogo, publicação ou credenciais.

## Referências históricas
- [49 - Marketron.docx](../../49%20-%20Marketron.docx), seção 45, 08/12/2026: gerente e quatro especialistas; pesquisa e mimetismo de anúncios, conteúdo, distribuição e análise.
- [CATALOGO-CORRIGIDO.txt](../../CATALOGO-CORRIGIDO.txt), Ecossistema B, página 12 e correções da página 14.
- [Catalogo-Projetos-2026-R10.docx](../../Catalogo-Projetos-2026-R10.docx), Ecossistema B.
- [Especificação do Marketron](https://github.com/douglascorreacavasso/Marketron/blob/main/documentos/ESPECIFICACAO_MARKETRON_VA.md) e matriz de encerramento.
- Esclarecimento do autor em 16/12/2026: Pesquisador especializado em técnicas e padrões de marketing na internet, para adaptar aos produtos próprios.

## Fundação V1.1
[Estrutura de repositórios, nomes e identidade](ESTRUTURA-REPOSITORIOS.md). As quatro fichas foram ampliadas com módulos, persistência, rotas propostas, estados, ordem de implementação e ensaios. A criação dos repositórios pelo autor precede a implantação dos esqueletos. Nenhum dos quatro aplicativos foi declarado construído nesta revisão.

## Revisão V1.2 — FOTON e rede adaptativa interna
[FOTON Studio](05-FOTON-STUDIO-ARQUITETURA.md) é ferramenta auxiliar transversal, com repositório independente criado e fundação V0.1 publicada em douglascorreacavasso/FOTON-Studio-Est-dio-de-Efeitos-e-Mimetismo-Fotogr-fico@7e39731. Não constitui quinto especialista de marketing; os quatro especialistas e o gerente permanecem. FOTON fornece receitas e artefatos não destrutivos para o Criador e outras aplicações, quando o contrato estiver implementado. O núcleo do Neural foi localizado no LAB_Arch-Neural-v15; a fundação FOTON usa reimplementação especializada de nós/arestas/experiências em SQLite. Integração direta do motor Neural original ainda pendente. A rede não aparece na UI. Repositórios dos quatro existentes: Pesquisador-de-Marketing, Criador-de-Conte-do-de-Marketing, Publicador-de-Marketing, Analista-de-Marketing. Documentos V1.2 explicitam posicionamento de controles. Sem remover motores do Marketron, sem declarar 100%.

## V1.3 — seis aplicações e aprendizado especializado
Marketron + quatro especialistas + FOTON. [Rede interna e Nerael](REDE-ESPECIALIZADA-NERAEL-V1.3.md), [padrão visual](PADRAO-VISUAL-E-ICONES-V1.3.md), [manifesto](REPOSITORIOS.json), [contrato JSON proposto](contratos/skill-experience-pack-v1.schema.json). Mapas de telas:
- [Marketron](TELAS-marketron.md)
- [Pesquisador de Marketing](TELAS-pesquisador-marketing.md)
- [Criador de Conteúdo de Marketing](TELAS-criador-marketing.md)
- [Publicador de Marketing](TELAS-publicador-marketing.md)
- [Analista de Marketing](TELAS-analista-marketing.md)
- [FOTON Studio](TELAS-foton-studio.md)

## Rodada V0.3 — serviços e contratos
[Relatório de implementação e evidências](RODADA-SERVICOS-V0.3-2026-12-16.md). Primeiros fluxos de ResearchPack, CreativePack, PublicationJob local e AnalysisReport publicados; FOTON valida receita congelada em pares separados. Workflow integrado no Marketron, com versões fixas. Não substituir requisitos do desenho V1.3 por este recorte funcional.

## Rodada V0.4 — interface e circuito
[Relatório de implementação](RODADA-INTERFACES-V0.4-2026-12-16.md). A central do gerente e as janelas dos especialistas suportam o fluxo assistido por arquivos. FOTON incorpora mesa de validação em três painéis. CI integrado corrigido para UTF-8 Windows; homologação gráfica e instaladores permanecem pendentes.

## Rodada V0.5 — bancadas especializadas
[Relatório de implementação](RODADA-BANCADAS-V0.5-2026-12-17.md). Formulário de pesquisa, laboratório A/B e mesa de camadas raster entregues em código; circuito do gerente atualizado para as novas revisões. Sem substituir as exigências restantes.

## Rodada visual 17/12/2026
[Capturas reais, auditoria e revisão](RODADA-AUDITORIA-VISUAL-2026-12-17.md). Seis interfaces executadas em Linux virtual, revisão funcional do layout, comparação CIS e experiências registradas em 13 repositórios participantes. Sem homologação visual Windows ou treinamento neural.


## Revisão V4 — 17/12/2026: arquitetura combinada antes da implementação
[Arquitetura combinada dos seis programas e matriz de operações/motores](ARQUITETURA-COMBINADA-V4-20261217.md). A reprovação visual e funcional dos cinco especialistas e a aprovação do Marketron foram incorporadas ao escopo: pesquisa do produto com mídias e postagens completas autorizadas, criação multimídia, preparo de publicação/CMP/New-API, laboratório analítico e editor profissional FOTON com mimetismo por região e lote. O documento V4 prevalece nas responsabilidades esclarecidas pelo autor e complementa o histórico sem apagá-lo. Preserva os 21 motores do gerente e estabelece seleção por capacidade, dependência/licença, contratos, aprendizado especializado, aceitação PTSA e homologação. Estado: arquitetura proposta; nenhum motor externo recém-integrado ou homologado nesta rodada.


## IMAGINE — fundação local e atualização do circuito V5 (17/12/2026)
[Arquitetura IMAGINE V0.1](../IMAGINE/ARQUITETURA-IMAGINE-V0.1-20261217.md): P01 existente no catálogo, estúdio de criação/composição, auxiliar transversal, distinto do FOTON. Código inicial local 0.1.0-alpha com seis testes aprovados e captura Linux. Repositório independente não confirmado e criação indisponível pela conexão atual; não contar como publicação própria. A integração IMAGINE → Criador/VID&A/FOTON permanece planejada. Prova cruzada V5 dos cinco especialistas: [CI Marketron](https://github.com/douglascorreacavasso/Marketron/actions/runs/50077378849) concluída success em Windows e Linux; circuito offline com dados sintéticos, sem UI, redes sociais ou CMP/New-API. Marketron aprovado permanece preservado.
