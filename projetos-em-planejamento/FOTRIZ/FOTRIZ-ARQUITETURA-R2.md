# FOTRIZ R2 — lógica executável de simulação, contratos e trilha futura

Complementa, não substitui FOTRIZ-ARQUITETURA-R1.md. Concepção: fábrica de **conjuntos** de motores em séries e esteiras, não clone do MOTRIZ. R2 detalha o núcleo de planejamento e prova e contém um protótipo R0 Python stdlib de **simulação determinística**, executado em nuvem. Ainda não executa motor real, não instala/ativa, não modifica grafos, não faz rede ou escreve projetos. Demais fases são especificações.

## 1. Responsabilidades
| Camada | responsável | resultado |
|---|---|---|
| intenção, objetivo, escopo/autorização | BIM, trio, mesa RIP/CCS | objetivo tipado e confirmação |
| catálogo e registro de capacidades | MOTRIZ, registro RIP candidato | versão exata, schema, proveniência e prova |
| composição de famílias e séries | FOTRIZ | receita, DAG, esteiras, dependências e orçamento |
| otimização/alternativas | CAIN/ATLAS/Fábricas, via contratos reais | alternativas, não ferramentas inventadas |
| executor | executor nativo isolado MOTRIZ/host autorizado | recibo de ação comprovada, sem shell livre |
| prova | PTSA/CERBERUS + oráculos independentes | métricas por componente e integração |
| aprendizado | MNEMOS/grafo por escopo | lições sanitizadas, sem copiar perfis |
| promoção | MOTRIZ/BIM + revisão de Douglas | candidata ou baseline preservado |

FOTRIZ começa mesa/módulo no MOTRIZ; se benchmark justificar, serviço local independente, mas sem criar outro aplicativo de propósito idêntico. Nenhuma rotina nova de catálogo, parser, driver ou banco que já exista de forma comprovada.

## 2. Topologia e fluxo
```mermaid
flowchart TD
 O[Objetivo + baseline + orçamento] --> R[Registro de capacidades pinado]
 R --> C[Compilar DAG e schemas]
 C --> G[Governador de slots e memória]
 G --> A[Esteira A]
 G --> B[Esteira B]
 G --> D[Esteira C]
 A --> J[Convergência tipada]
 B --> J
 D --> J
 J --> T[Prova independente baseline x candidata]
 T -->|ganho e sem regressão| P[Candidata para revisão MOTRIZ]
 T -->|falha/empate/insuficiência| X[Baseline preservado]
 G -. checkpoint .-> K[Ledger]
 A -. receipt .-> K
 B -. receipt .-> K
 D -. receipt .-> K
```
Cada esteira é sequência de estágios; uma série pode fazer fan-out sobre o mesmo insumo e convergir somente quando todos pais foram comprovados. Não confundir quantidade de tarefas com quantidade de motores novos. Determinar custo antes de iniciar. A prova de integração testa o conjunto, não deduz que passe porque partes passaram.

## 3. Contratos de referência
Contrato R0 simulado (ver código `prototipo-r0/fotriz_core.py`): SeriesSpec contém series_id, seed, budget={workers,cpu,ram_mb,vram_mb}, source={schema,sha}, stages[{id,lane,capability,inputs,timeout,max_attempts}]. Capacidade tem engine/version, artifact_sha/contract_sha/proof_sha, proof_status, effect, ports, output, resources, duration e retry_safe. Todos IDs de fixture são fictícios, não facturais. Cada input liga nome de porta a uma etapa anterior ou source; compile_series exige versão e prova pinadas, effect=none, tipos exatos e DAG acíclico. Limite 128 etapas/128 capacidades, 8 portas, 2048 eventos; cota de fixtures, não escala infinita.

Contrato R1 futuro: `SeriesSpecV1` acrescenta objective/criteria hash, scope/authorization, baseline_ref, gate, immutable_artifact_refs; `ResourceLease` inclui worker, operation bound, expected revision, idempotency key e expiração; receipt nativo inclui output schema/sha, efeito, prova, métricas, timestamps, hashes da versão e scope. Comparação de schema exige semântica, unidades, faixas e fallback (tipo nominal R0 é insuficiente). Se saída não valida, bloqueia dependentes; não reaproveitar cache de resultado sem prova.A chave de cache real deve conter versão/artefato, contrato, input, parâmetros, seed, versão do executor e escopo autorizado. Cache cross-projeto somente quando dado publicável e contrato igual.

## 4. Núcleo do código R0 (implementado)
`compile_series(spec,catalog)->{plan,plan_sha}` valida antes de executar; grafo topológico estável.
`checkpoint(plan)->{state,checkpoint_sha}` constrói estado puro; `simulate(plan,cp,outcomes,stop_at)` usa relógio lógico, outcomes declarados sintéticos, reservas de cota e round-robin por lane. Enquanto houver lease ativo, não repetir a mesma chave; cache por conteúdo após verificação. Timeout/retry só idempotente conforme contrato, no máximo três tentativas, falha propaga blocked. Retomada com checkpoint recompõe ordem e recibos determinísticos. `convergence(baseline,candidate,min_gain)` exige holdout igual, prova distinta, ganho mínimo e não regressão; retorno candidate_for_review, nunca promoção.

O R0 não é worker real. Os resultados simulados são hashes de fixture key, não outputs de motores reais. Checkpoint hash detecta divergência de conteúdo, não autenticação; persistência/cas/revogação exigidos no host. O teste detectou diferença de cursor ao retomar: corrigido avanço da rodada apenas quando despacho/cache produz progresso. A suíte verifica exatamente o mesmo resultado após retomada.

## 5. Modelo de módulo R1 (especificação, não implementado)
```text
fotriz/
  contracts.py       # schema de série, etapa, receipt; adaptador para catálogo real
  compile.py         # resolução exata, semântica de portas, DAG, efeitos
  ledger.py          # DB, revisão CAS, event log e checkpoints autenticados
  scheduler.py       # seleção de etapas prontas, fair-share, leases, quotas
  executor_adapter.py# somente registro/binding nativos; não executa arbitrary code
  cache.py           # conteúdo/escopo, TTL e evidência, proteção de artefatos
  evaluate.py        # oráculos, métricas, holdout, Pareto e rollback
  packager.py        # manifesto de conjunto, contratos/pais/versões/licenças
  adapters/          # MOTRIZ, BIM, CAIN, Fábricas; cada um pinado e revisado
  ui/                 # reutiliza aplicação desktop nativa
```
Interfaces de projeto:
- `resolve_capability(id,version,scope)->Binding|Gap` retorna registro observado/provenance/authorization, nunca inferência só pelo nome.
- `compile_series(spec,catalog_snapshot)->ValidatedPlan` rejeita incompatibilidade/ciclo/falta de prova e não escreve.
- `reserve(serie_id,revision,stage_id,resource_snapshot)->Lease|Wait` operação CAS; um único vencedor. Sem retry quando resultado anterior é desconhecido.
- `verify_receipt(lease,receipt,output)->Verified|Abstain` correlaciona hash/versão/efeito, prova independente, sem aceitar booleano do renderer.
- `settle(lease,verified,expected_revision)->Checkpoint`; em erro/desconexão, lease desconhecido continua até reconciliação, não duplica.
- `evaluate_family(outputs,baseline,fixture_holdout,metric_policy)->Gate`; separa ganhos por objetivo e custo, exige tolerância e não regressão.
- `pack_candidate(gate,proofs,licenses)->CandidateManifest`; nunca ativa, promoção nativa autorizada.

Persistência proposta: SQLite com transação curta, CAS revision, tabela de leases única por idempotency key, heartbeat bounded; artefato por SHA em cofre do escopo, dados grandes por referência. Histórico mínimo preservado e rotinas de limpeza apenas de temporário autorizado, sem apagar prova/original. Autenticar checkpoint no host e reconciliar lease órfão. Estado R0 usa Python dict apenas, não prova durabilidade de SQLite.

## 6. Guardas e fases
- R0 concluída **simulação** (16/16 unitários, código incluído).
- R1: prova de dois motores reais existentes de baixo risco e dados sintéticos, adaptador de contrato e autorização; comparar família vs baseline; nenhuma ativação.
- R2: 4 esteiras e séries concorrentes em host autorizado; mesurer CPU/RAM/VRAM p95 e timeout real, não confiar em ticks simulados.
- R3: histórico/recuperação após queda, limites, licença e fonte; teste independente e comparativo em consumidores.
- R4: integração native receipts com MOTRIZ/BIM/RIP, tela real, exportação candidata e rollback; aprovação humana antes da promoção.

## 7. Evidência desta rodada
`python -B -m unittest -v` em prototipo-r0 (Python 3.12), 16/16: tipos/ciclo, autorização de efeitos (efeito externo recusado), prova ausente, cota, timeout, falha pai/descendente, retry seguro, cache/in-flight, retomada, adulteração de plano/checkpoint, convergência e escala. 6 etapas: serial 18 ticks, paralelo 12 ticks com 2 workers, pico 512 MiB declarados, 1 cache hit; 100 jobs sintéticos/4 esteiras: serial 300 ticks, paralelo 77 ticks, 4 workers/1024 MiB declarados. Ticks e recursos **simulados**, não benchmark CPU/RAM do PC. O output final fixture é igual entre serial/paralelo. Não comprova eficiência real de motors/threads, rede, interprocessos ou fabricação de novos motores.
