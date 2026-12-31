# Oportunidades complementares — revisão R2

São propostas para aumentar capacidade transversal, não nomes de novos programas. A classificação considera os motores e módulos já conhecidos/registrados; nenhum inventário público prova instalação ou disponibilidade. Antes de produzir motor novo, usar auditoria MOTRIZ, registro de capacidades, contratos de entrada/saída e teste de lacuna. Não reabrir apps excluídos, não duplicar SINAPSE (plano separado), nem transformar os títulos antigos em programas novos automaticamente.

| ID | oportunidade | destino e classe | prioridade |
|---|---|---|---|
| C01 | Registro de capacidades / versionamento verificável | RIP + MOTRIZ — R (candidato já desenvolvido) | P0 |
| C02 | Banco de casos adversariais e dados de referência | CERBERUS/ARGOS/GÊNESIS + MOTRIZ — R/M condicional | P0 |
| C03 | Custódia de evidência e artefatos por conteúdo | FAVO/MNEMOS/RIP — R | P0 |
| C04 | Observabilidade de consumo de motores | BIM + MOTRIZ — R/M condicional | P0 |
| C05 | Verificador de compatibilidade/transformação tipada | FOTRIZ + OFÍCIO/POLIFILTRO — R/M condicional | P0 |
| C06 | Política de autoria/licença e uso de assets | FOTON/PLAYER/BIM/MEGAVisi — R | P1 |
| C07 | QA acessibilidade, legibilidade e movimento | CROMAVÉU/FOTON/PLAYER/CIS + visual MOTRIZ — R/M condicional | P1 |
| C08 | Aprendizado com falhas, isolamento e regressão | GÊNESIS/MNEMOS/CAIN/NEURONA — R | P1 |

## C01 — registro de capacidades / versão exata
**Lacuna:** nome/saúde no catálogo não comprova prova da versão ativa; RIP precisa distinguir ferramenta publicada, candidata, instalada e autorizada. Já há candidato `rip.capability-registry/1` para revisão; não criar programa.
- Interfaces: `Capability(id,version,input_schema,output_schema,source_sha,contract_sha,proof_sha,effect)`; `Binding(runtime_sha,project_scope,observed_at)`. Registro pergunta ao MAIN por evidência, não habilita comando.
- Frente paralela A: importar manifestos MOTRIZ pinados sem dados privados; B: validar schema/versão; C: adaptar lista real RIP e confirmar receipt. Sem dispatch até teste nativo.
- Dependências: I07, A17, A10 (consumidores). Aceite: conflito, hash divergente, versão faltante, grant vencido e resultado unknown; zero falsa disponibilidade e zero execução arbitrária. Evidência atual: 41/41 testes sintéticos de registro; binding instalado ainda ausente.

## C02 — banco de casos independentes
**Lacuna:** exemplos do motor não são automaticamente controle independente; é preciso manter corpora de adversários e fixtures com versões, sementes, licença e grupo de split. Reusar CERBERUS/ARGOS/GÊNESIS, não um novo app; motor de geração de casos se auditoria não achar.
- Contrato `Case(id,group,seed,input_schema,oracle,expected,split,source_sha)`; `Evaluation(candidate,baseline,metrics,failures)`. Proibir exemplos de treino/validação/teste no mesmo grupo.
- Paralelo: geradores por domínio, oráculos independentes e comparação; integração no Banco de Provas depois. Revisão de licença e de dados sintéticos.
- Dependências: C01, MOTRIZ, A17; A04/A03/A12 precisam desses corpora. Aceite: cobertura de inválidos, aliases, deriva e cases raros; detectar leakage, abstenção e regressão por subgrupo. Métricas: recall de falhas implantadas, precisão, custo por caso; sem prêmio por volume.

## C03 — custódia de evidências/artefatos
**Lacuna:** repetir cópias, relatórios enormes e recibos sem arquivo verificável. Reusar FAVO para referências paginadas e ledger nativo de RIP; SINAPSE é memória documental 3D separada, não duplicar.
- Contrato `ArtifactRef(sha256,bytes,schema,scope,origin,retention)`; `EvidenceLink(parent_sha,output_sha,receipt_id)`. Cache conteúdo imutável, não path; referência anterior preservada após atualização.
- Paralelo: modelo de índices/hashes, quotas e exportação mínima; recuperação teste e coleta autorizada depois. Não apagar arquivos originais; descarte de temporários somente confirmação/política clara, preservar prova.
- Dependências: C01/C02, A17/I07. Aceite: 1000 referências fictícias, arquivo adulterado, checkpoint restaurado, falta de página e escopo errado; 100% integridade, medir bytes evitados. FAVO 0.1.1 candidato tem cache com 2,05× na fixture repetitiva, não prova esta integração.

## C04 — observabilidade de motores em consumidor
**Lacuna:** contador de trabalhos não comprova melhora; medir versão utilizada e resultado real, sem misturar saúde de motor/treino de negócio. R/M condicional, manter BIM/MOTRIZ.
- Contrato `RunObservation(engine@version,input_hash,consumer,wall_ms,cpu_ms,ram_peak,status,receipt)`; sumarizar p50/p95, taxa de falha, abstenção e regressão por versão, sem gravar payload privado.
- Paralelo: instrumentação de executor em fixture, painel de custo, detector de estagnação; adaptar consumidores depois de pin da runtime.
- Dependências C01 e I07/A17. Aceite: 100 execuções simuladas e 3 cargas reais autorizadas no futuro; distinguir espera, timeout, falha, sucesso; nenhuma métrica inventada. Benefício só quando mudança reduz custo sem pior qualidade.

## C05 — compatibilidade de portas, unidade e schema
**Lacuna:** motores podem ter tipos iguais ("objeto") com semânticas/unidades incompatíveis. Reusar OFÍCIO, POLIFILTRO, Fábricas de Receitas e registro tipado; motor novo só se conversão semântica explícita não existir.
- Contrato `PortSchema(id,fields,units,range,nullable,version)`; `Adapter(from,to,loss_policy,proof_sha)`. Conversão fechada com perda declarada e rollback, nunca coerção silenciosa; grafo de adapters selecionado por custo e prova.
- Paralelo: biblioteca de tipos/unidades e exemplos; validador DAG e comparação ida/volta; integração FOTRIZ depois. Sem inferir unidade de nomes.
- Dependências C01/C02/A17, aplicações I05/A06/A07/A12. Aceite: unidade errada, optional/required, enum, overflow, ciclo, duas rotas incompatíveis; 100% recusas previstas, erro máximo explicitado. Avaliar reutilização antes de criar um motor "tradutor universal".

## C06 — licenças e direitos de artefatos
**Lacuna:** publicação nem sempre concede direito de cópia ou derivação; assets privados e de terceiros não devem entrar automaticamente na base pública. Módulo de política comum, R.
- Contrato `AssetRights(asset_sha,source,license_id,permitted_use,attribution,review_required)`; estado unknown por padrão. A publicabilidade é decisão separada da validade técnica.
- Paralelo: inventário de metadados e política de saída; UI review; testes de exportação e prevenção de mistura local público/privado. Não coletar contratos privados ou copiar conteúdo.
- Dependências A03/A04/A09/A10, C03. Aceite: fixtures permissivas e restritivas, licença ausente/permissão incompatível; nenhuma publicação automática, atribuição mantida. Revisão humana/legal quando necessário.

## C07 — QA visual transversal
**Lacuna:** bonito não equivale a legível/usável, e estética do usuário permanece. Reaproveitar motores de contraste/composição/qualidade visual, CROMAVÉU e FOTON; motor novo somente para métrica que não existir.
- Contrato `ViewFixture(bounds,colors,text_sizes,interactive_regions,animation_spec)`; `AuditResult(metric,threshold,location,evidence)`. Auditoria read-only, não redesenha ícone/tela.
- Paralelo: contraste, overflow/teclado, movimento/redução e fixtures de resize, cada um independente; resultado no painel de revisão.
- Dependências A03/A08/A16/A10; aprovação estética do usuário separada. Aceite: 20 layouts sintéticos, contraste, texto cortado, foco e movimento; listar falso positivo/limitações, corrigir só via fluxo nativo autorizado.

## C08 — currículo de falhas e aprendizado protegido
**Lacuna:** aprender com erro exige controle de deriva, suporte, conflito e grupos; não promover uma melhoria média que destrói outro caso. Reusar GÊNESIS/MNEMOS/CAIN/NEURONA, não nova IA.
- Contrato `Experience(scope,task,seed,feedback,source_hash,train_group)`; `Lesson(id,criterion,proof,version)`. Aprendizado isolado por projeto e origem; review rótulos conflitantes antes do treino.
- Paralelo: geração de desafios e guardas de versões, monitor de drift, avaliação por grupo, replay. Integração com BIM após teste de escopo.
- Dependências C02/C03/C04. Aceite: mudança legítima vs regressão minoritária, rótulos insuficientes/conflitantes, avaliação holdout; NEURONA guarded_fit candidata demonstrou veto de regressão escondida em fixture. Sem alegar aprendizado generalizado.

## Priorização e novos programas
Primeiro C01–C05 porque reduzem retrabalho em todas as 24 ideias. C06–C08 em paralelo depois dos contratos. **Zero novos programas recomendados neste momento**; três famílias de motor novo possíveis apenas se auditoria comprovar falta (gerador adversarial, observabilidade especializada, adaptação/QA visual tipada); inicialmente todos como competências dos programas existentes. Se uma capacidade já presente satisfizer o contrato e prova, não construir outra. FOTRIZ continua módulo futuro sob prova; decisões de prioridade e promoção pertencem a Douglas.
