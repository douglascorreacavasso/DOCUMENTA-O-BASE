# FOTRIZ — fábrica de conjuntos de motores (proposta candidata R1)

**Estado:** ideia registrada; proposta documental, não implementada, não instalada, sem alteração no catálogo ativo. **Ordem:** fila futura, respeitando o término/homologação da fila atual. **Conceito de Douglas:** uma fábrica que produz conjuntos inteiros de motores em séries, com várias esteiras de operações paralelas que convergem para um item final melhorado.

## 1. Necessidade e fronteiras
A finalidade não é criar um MOTRIZ duplicado. MOTRIZ fabrica, registra, testa, treina, clona e versiona motores individuais; FOTRIZ trabalha no nível superior de **receitas compostas, famílias de motores e lotes**, conservando contratos, proveniência, compatibilidade e provas. Um conjunto pode conter 3–100+ componentes, dependendo do objetivo e do orçamento, sem estabelecer quantidade mínima artificial. Cada esteira poderá examinar o mesmo insumo imutável por métricas diferentes ou consumir as saídas tipadas de uma etapa anterior. O resultado pode ser um supermotor, um conjunto coordenado ou um artefato melhorado; a forma final depende das provas, não da mera fusão.

FOTRIZ não substitui:
- MOTRIZ: registro e ciclo de vida do motor; contratos, PTSA, promoção/rollback.
- Fábricas: regras, fórmulas, receitas e metacognição são serviços chamados por contratos.
- CAIN: criação de alternativas; ATLAS: otimização; CERBERUS: validação; MNEMOS: memória e lições sanitizadas.
- BIM: priorização/coordenação e acompanhamento de portfólio; ÍMPETO/EXEGESE/Executor Universal: intenção, planejamento, execução autorizada; RIP: desenvolvimento/correção do software.
- Programas consumidores: PLAYER, FOTON, ROBOFICINA, etc. preservam design, projetos e bases próprias.

**Critério de independência:** começar como mesa/módulo de FOTRIZ no MOTRIZ com API independente. Só criar executável ou repositório separado se o benchmark demonstrar uma necessidade própria de orquestração que não caiba na Fábrica de Receitas/MOTRIZ. Não duplicar conhecimento nem escrever modificações por baixo dos fluxos nativos. Grafo de competências consultado por versão, sem copiar pesos/bases privadas.

## 2. Arquitetura e interfaces

```mermaid
flowchart LR
    O[Objetivo + restrições + baseline] --> P[Compilador da receita e contratos]
    C[MOTRIZ: catálogo versões/contratos/provas] --> P
    P --> V[Validação do DAG e custo]
    V --> Q[Governador de recursos + filas]
    Q --> A[Esteira A: análise]
    Q --> B[Esteira B: alternativas]
    Q --> D[Esteira C: métricas/inspeção]
    A --> J[Barreira tipada / convergência]
    B --> J
    D --> J
    J --> E[Fusão ou composição candidata]
    E --> T[CERBERUS/PTSA: teste independente A/B]
    T -->|ganho comprovado| R[Recibo, candidata no MOTRIZ]
    T -->|falha, empate ou insuficiência| X[Conservar baseline e explicar]
    R --> N[Revisão e promoção nativa autorizada]
    Q -. checkpoint .-> L[Ledger local por trabalho]
    J -. evidência .-> L
    T -. evidência .-> L
```

- **Intérprete:** recebe descrição, objetivos mensuráveis, artefato/contratos, destino, prazo e restrições. Abstenção em objetivo ambíguo; nenhuma ação externa implícita.
- **Catálogo federado:** resolve IDs e versões exatas, prova publicada, metadados de licença, consumidores, dependências e capacidades; registra ausência de evidência. A busca é híbrida por tipo, assinatura, tags e grafo, com explicação de cada escolha.
- **Compilador:** transforma receita em DAG tipado; separa lote, esteira, etapa e unidade de trabalho. Valida que entradas/saídas casam, não há ciclos, que nenhuma etapa tem função/efeito fora do escopo, que o orçamento pode ser atendido. Se exigir adaptador, proposição para MOTRIZ sem instalar automaticamente.
- **Scheduler:** fila de predecessores concluídos; processos ou workers autorizados separados por tarefa, limites de CPU, RAM e VRAM reais, timeout, retry limitado, fair-share por série e prioridade. Não paralelizar etapas com dependência escrita; serializar promoção, instalação e efeitos. Entrada e cache somente leitura; não chamar exec arbitrário. Cancelamento cooperativo, proteção contra sessão órfã.
- **Esteiras:** cada esteira define pipeline reutilizável e parâmetros congelados; série S1 pode produzir candidatos em A/B/C, S2 pode reutilizar resultados já provados. Unidade de trabalho ganha idempotency_key, hash de entrada e versão de motor; resultados não misturam projetos.
- **Convergência:** aceita outputs que satisfazem schema e prova; compara dimensões independentes/contraditórias; não concatena resultados como se fossem verdade. Escolha por Pareto, dominância ou regra explícita com pesos congelados antes dos testes. Quando unir partes, validar contratos dos pais, integração e regressão de ambos. Empate/ganho não demonstrado mantém baseline. Nunca agregar confiança de provas correlacionadas como se fossem independentes.
- **Provas:** caso de controle e contraexemplo, sementes, teste fora do ajuste, repetibilidade, consumo, limites/erros de entrada, compatibilidade consumidor, tolerância a falha e comparação A/B com versão anterior. PTSA nativo de MOTRIZ/CERBERUS complementado por integração de cadeia. Relatório registra perdas e ganhos; decisão final humana para promoção sensível.
- **Empacotador:** manifesto do conjunto, versões dos pais, contratos, receitas, licenças, testes e hashes de pacote. Resultado vira candidata, não binário instalado nem execução automática. Motor gerado avaliado individualmente no MOTRIZ antes de consumo.
- **Memória:** status e resultado por execução, checkpoints por etapa, cache por hash (não por nome), expiração e retomada. Lições generalizadas alimentam MNEMOS/grafo mediante autorização. Não armazenar dados privados no Git nem enviar a terceiros.

### 2.1 Contrato de série (exemplo sintético)
```json
{
  "schema": "fotriz.series.v1",
  "serie_id": "texto-sintetico-01",
  "objetivo": "normalizar texto e verificar integridade sem perder caracteres",
  "baseline": {"engine":"normalizador-referencia", "version":"1.0.0", "sha256":"<hash_verificado>"},
  "orcamento":{"workers":2,"cpu_cores":2,"ram_mb":1024,"gpu_mb":0,"timeout_s":120},
  "esteiras":[
    {"id":"a","stages":[{"id":"a1","motor":"<motor_catalogado>@<versao>","deps":[],"in":"texto.v1","out":"texto_normalizado.v1","efeitos":"nenhum"}]},
    {"id":"b","stages":[{"id":"b1","motor":"<motor_catalogado>@<versao>","deps":[],"in":"texto.v1","out":"metricas.v1","efeitos":"nenhum"}]}
  ],
  "convergencia":{"deps":["a1","b1"],"criterio":"integridade obrigatoria; menor erro; custo como desempate"},
  "gate":{"holdout":"<sha256>","ganho_minimo":0.01,"regressao_maxima":0,"revisao":true}
}
```
Os identificadores entre sinais de menor/maior são placeholders de planejamento, não motores existentes nem hashes reais. Contratos de output precisam incluir unidade, intervalos, formato, erro e semântica; para artefato, SHA-256 e conteúdo referenciado.

### 2.2 Estrutura persistente
- `series(id,obj_hash,baseline_hash,recipe_hash,state,budget,owner,created)`
- `stages(serie,id,engine_id,engine_version,contract_hash,input_hash,state,attempts,lease_until,started,ended)`
- `artifacts(sha,type,schema,path,length,source_run,protected)`
- `receipts(serie,stage,attempt,parents_hash,result_hash,exit_code,metrics,gate,reason,time)`
- `decisions(id,serie,baseline,candidate,metrics,proof_hash,verdict,reason,authorized_by)`
- SQLite com transações, WAL se compatível e concorrência restrita. Artefatos temporários numa raiz dedicada da FOTRIZ, não misturar com projetos de usuário. Um ponteiro para dado grande, não duplicação de arquivos. Preservar recibo mínimo e SHA após limpeza autorizada dos temporários.

## 3. Lógica concreta / pseudocódigo

```python
def iniciar(pedido):
    spec = interpretar_validar(pedido)
    baseline = resolver_versao_exata(spec.baseline)
    recipe = compilar_dag(spec, catalogo_motriz_snapshot())
    # TopologicalSorter ou equivalente, só depois de validar tipos e efeitos.
    if possui_ciclo(recipe) or not contratos_compativeis(recipe):
        return recibo("bloqueado", motivo="ciclo ou contrato incompatível")
    save_atomic(serie(spec, recipe, baseline))
    return executar_serie(spec.id)

def executar_serie(serie_id):
    s = recuperar_checkpoint(serie_id)
    while s.tem_etapas_pendentes():
        prontas = s.etapas_sucessoras_com_pais_verificados()
        if not prontas and not s.ativas():
            return finalizar("bloqueado", explicar_dependencias(s))
        for etapa in prontas:
            if not recursos_reservaveis(etapa, s.budget):
                continue
            chave = hash_canonico(etapa.versao, etapa.contrato, etapa.inputs, s.seed)
            if cache_verificado(chave):
                confirmar_resultado_atomico(etapa, cache[chave])
                continue
            lease = reservar_worker_autorizado(etapa, chave, limites=s.budget)
            despachar_em_sandbox(lease, entrada_imutavel=True, rede=False)
        for ev in colher_eventos_com_timeout():
            if ev.schema_ok and ev.hash_ok and ev.lease_valido:
                registrar_receipt(ev)
            elif retry_seguro(ev, limite=2):
                reprogramar_com_novo_lease(ev)
            else:
                bloquear_dependentes(ev)
            atualizar_checkpoint_atomico(ev)
        if estagnacao_sem_progresso(s, max_ciclos=3):
            return escalar_com_evidencia_para_gerente(s)
        if cancelamento_solicitado(): return pausar_com_checkpoint(s)
    resultados = outputs_validados(s)
    candidato = convergir(resultados, baseline=s.baseline, criterio=s.criterio_congelado)
    prova = avaliar_ab_independente(candidato, s.baseline, s.holdout)
    if not prova.gates_ok or prova.regressao or not prova.ganho_minimo:
        return recibo("baseline_preservado", prova)
    return registrar_candidata_no_motriz(candidato, prova, revisao_obrigatoria=True)
```

**Estado:** RASCUNHO → PLANEJADA → VALIDADA → FILA → EXECUTANDO → CONVERGINDO → PROVANDO → CANDIDATA ou BASELINE_PRESERVADO; estados auxiliares PAUSADA, FALHA_PARCIAL, BLOQUEADA, CANCELADA. Um lease vencido é reavaliado, não duplicado cegamente. Cada retorno tem recibo. Se etapa com efeito possível não for idempotente, nenhuma repetição automática; a sessão passa para revisão.

## 4. Telas propostas
1. **Galpão de séries:** linhas com objetivo, conjunto, saúde, progresso por esteira, última evidência e próxima dependência. Criar/duplicar receita, pausar, retomar, abrir. Atualização mediante consulta real, sem spinner de progresso fictício.
2. **Prancheta de esteiras:** canvas DAG, trilhos coloridos lado a lado, arrastar motores elegíveis do catálogo, portas tipadas, ligação de saídas, legenda de uso/consumo. Inspecionar contrato, SHA, dependências e exemplos. Pré-visualizar plano e custo antes de executar. Ciclo/porta inválida em vermelho com mensagem legível.
3. **Sala de operações:** workers e filas, CPU/RAM/VRAM, tempo, checkpoints, alertas, falha parcial, ações explícitas. O operador pode cancelar uma esteira sem publicar resultado parcial automaticamente.
4. **Convergência e banco de provas:** baseline vs cada candidato, diffs de contratos/artefatos, tabela de Pareto, erros, regressões, orçamento, justificativa e abstenção; abrir recibos. Botões: criar candidata, conservar anterior, voltar ao planejamento. Nunca “aprovar tudo” por default.
5. **Biblioteca de receitas/conjuntos:** busca por competência, histórico, genealogia, versões e consumidores. Reabrir série, ajustar pesos, revogar/rollback pelo MOTRIZ. Conversa contextual via CCS/EXEGESE e trilho do BIM para status, sem nova IA proprietária por padrão.
Visual: mesa desktop responsiva, áreas operacionais com contrastes e ícones, neon suave em vidro sem comprometer legibilidade; controles integrados, sem recriar a UI nativa existente.

## 5. Critérios de prova e entregas incrementais
- R0: só simulação com DAG de 6 etapas e 2 esteiras, sem executar motor arbitrário. Testar ordem, prontidão, ciclo, timeout, falha pai, retomada, cache e idempotência.
- R1: 2 famílias pequenas de motores MOTRIZ de dados sintéticos, comparar com monolito/sequencial; contratos do conjunto e teste A/B. Não publicar sem ganho ou função nova verificável.
- R2: 4 esteiras, séries concorrentes, 100 jobs simulados, pressão de recursos; orçamento jamais ultrapassado; sem efeitos no sistema/arquivos externos.
- R3: mensurar escala real com pool autorizado, prova independente de não regressão, teste de falha/queda e recuperação, revisão de licença/fornecedores. Limites medidos, sem prometer desempenho ilimitado.
- R4: integrar receptores via API de MOTRIZ e BIM; validar que o recibo nativo existe, tela mostra estado real e consumidor escolhe versão, rollback completo.
- Gate: zero promoção indevida, zero entrada não autorizada, zero alteração de originais, 100% rastreabilidade de evidência nos fixtures; ganho definido por objetivo, não pelo número de motores.

## 6. Referências primárias e decisão técnica
- [Python 3.12 graphlib](https://docs.python.org/3.12/library/graphlib.html): ordenação pelas dependências e liberação dos nós prontos; candidato à primeira versão local.
- [Dask — Task Graphs](https://docs.dask.org/en/stable/graphs.html) e [Scheduling](https://docs.dask.org/en/stable/scheduling.html): grafos e escalonadores alternativos quando a escala justificar; custo de transferência deve ser medido.
- [GitHub Actions — matriz de jobs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations): execução de variantes independentes e limite de paralelismo no CI; não é o executor local da FOTRIZ.
- [SimPy — shared resources](https://simpy.readthedocs.io/en/stable/simpy_intro/shared_resources.html): modelagem de disputa de recursos, útil para simular esteiras e filas antes de implementar.
- [MOTRIZ](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/tree/0302b12885ff6f72f2771272a1f14b7f4150654e): fonte real para contratos, versões, provas, extrator e fusão. Auditoria mostra que nem todo registro publicado é executável: o planejador precisa distinguir 435 IDs/507 versões da fração com prova/habilidade disponível.

**Decisão:** prototipar módulo local mínimo com Python stdlib e contratos nativos, não instalar dependências pesadas nem duplicar o ecossistema. Qualquer expansão depende de benchmark e aprovação no MOTRIZ. Os módulos acima são especificados, não homologados.
