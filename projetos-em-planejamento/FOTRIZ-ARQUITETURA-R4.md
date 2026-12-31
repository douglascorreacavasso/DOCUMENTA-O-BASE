# FOTRIZ R4 — Fábrica de fábricas tecnológicas (correção conceitual de 31/12/2026)
Esta revisão complementa R0/R1/R2/R3. Douglas definiu que **o MOTRIZ cria e melhora motores; a FOTRIZ compõe motores e submotores em fábricas especializadas**. FOTRIZ não é substituto do MOTRIZ, nem apenas uma fila de execução. O produto dela é um conjunto de mini-programas/receitas executáveis reutilizáveis e independentes do caso inicial, com entradas, saídas e prova de integração. R1 já possui composição sob contratos limitados; esta R4 é especificação de evolução, não anúncio de implementação integral.

## Três formas de produção
1. **Esteira de aprimoramento:** Entrada → Motor A → resultado intermediário → Motor B → Motor C → Produto. Cada motor efetivamente recebe o output real anterior, mantendo versão, parâmetros, vínculo de proveniência e critérios.
2. **Esteiras independentes sobre o mesmo objetivo:** A, B e C trabalham aspectos distintos em paralelo (por exemplo conteúdo, visual, controle de qualidade). Cada uma tem sua própria sequência, recursos e critérios. Nenhuma promete compatibilidade por nome.
3. **Esteiras de partes:** cada linha produz um componente com tipo/identidade próprios. Um motor integrador registrado recebe os componentes reais, valida portas, resolve compatibilidade e produz um novo artefato final. Se componente ausente ou conflito, para para revisão; não simular execução bem-sucedida. O integrador pode também ser sequência de composição.

```mermaid
flowchart LR
  I[Brief tipado] --> A1[Motor A1]
  A1 --> A2[Motor A2]
  I --> B1[Motor B1]
  B1 --> B2[Motor B2]
  I --> C1[Motor C1]
  C1 --> C2[Motor C2]
  A2 --> J[Motor integrador]
  B2 --> J
  C2 --> J
  J --> V[Prova de produto e não regressão]
  V --> F[Fábrica tecnológica reutilizável]
  A1 -. lacuna .-> M[MOTRIZ: proposta de motor]
  J -. lacuna .-> M
  M -. capacidade validada .-> I
```

## Produto da FOTRIZ
- `FactorySpec`: id, nome, finalidade, tipo de produto, input/output schema, esteiras, etapas, dependências, versão e hash exatos dos motores/submotores, parâmetros permitidos, limites, integrador e política de avaliação.
- `FactoryRunner`: resolução de capacidade registrada, executor isolado autorizado e gatilho explícito; DAG, lease/CAS, checkpoint, recuperação, limites CPU/RAM/VRAM e armazenamento.
- `FactoryPackage`: receita compilada, mini-programa/fachada ou adapter autorizado, manifesto de versões/licenças, interface/CLI compatível, caso de prova, recibos, rollback e instruções de operação. O usuário pode reutilizar a fábrica sem refazer planejamento.
- `FactoryRunReceipt`: etapa, entrada/saída verificável por hash, duração, custo, status, evidência, integrador e teste do conjunto. Comparar execução sequencial e paralela para verificar equivalência quando semântica permite.
- `MotorNeed`: ausência ou limitação constatada, entrada/saída, testes e alternativas, prioridade, motivo e benchmark. Enviar proposta estruturada ao MOTRIZ via capacidade registrada; MOTRIZ é responsável por projetar, testar, versionar e publicar o motor, não FOTRIZ. Enquanto faltante, fábrica fica candidata incompleta, sem inventar output. Recompilar quando versão real validada existir.

## Exemplo civil de fábrica mini-programa
Fábrica de material didático próprio: esteira texto estrutura um conteúdo autorizado; esteira visual compõe somente elementos próprios/licenciados; esteira QA verifica critérios de legibilidade e campos; integrador junta os resultados num pacote reutilizável de aula. Não copiar ativos ou mídia de terceiros. Este exemplo é proposta, não capacidade atual comprovada. Exigir motor existente por etapa e teste de oráculo em conteúdo sintético; preservar qualquer motor ou projeto original.

## Entrega incremental
- R1: execução dos dois motores nativos comprovada sob escopo limitado (diagnóstico e verificação); mantém baseline.
- R2 próximo: builder serial + paralelo, catálogo de fábricas, integração real de partes usando um motor integrador comprovado, export pacote reutilizável, proposta MotorNeed com recibo/não execução quando falta provedor. Tentar reexecutar pacote em fixture isolada sem redescobrir/editar etapas. Se não houver integrador capaz, registrar lacuna ao MOTRIZ e não chamar de fábrica final.
- R3 futuro: múltiplas famílias de fábricas tecnológicas, execução independente, prova de cada parte e da composição, comparação de qualidade com baseline e análise de custo, catálogo de dependências reusáveis, revisão antes de ativação.
- Interface: mesa de desenho de fábrica (arrastar motores de catálogo, esteiras, conexões), mesa de execução (progresso, checkpoint, resultados), mesa de biblioteca de fábricas (versões/export) e painel de lacunas ao MOTRIZ. Manter identidade FOTRIZ e uma pasta de programa.
- Provas mínimas: fluxo A→B→C com recibos de dependência, três linhas distintas com integração sem perda ou colisão, bloqueio por schema incompatível/parte faltante, retomada idempotente, medição real versus baseline, export/reprodução. Sem promoção automática, sem executar ferramenta arbitrária, sem intervenção física ou dados privados.
