# PTSA — Protocolo de Teste Sequencial e Autoaperfeiçoamento

**Versão:** 1.0 | **Data:** 14/12/2026 | **Estado:** especificação normativa inicial, não um executor implementado

## 1. Objetivo e alcance

Estabelecer um processo repetível de investigação, desenvolvimento, testes e evolução autônoma supervisionada de software. O solicitante define o alvo e o orçamento; a bancada identifica oportunidades e defeitos sem depender de novas sugestões humanas a cada rodada. O protocolo atende software desktop, web, mobile, jogos, simulação, APIs, ferramentas de dados e outros sistemas. Pode abranger todo o produto ou somente uma funcionalidade. A autonomia não autoriza extrapolar o escopo, alterar dados reais ou omitir limitações.

Os termos **DEVE**, **NÃO DEVE** e **PODE** indicam obrigação, proibição e opção, respectivamente. Em conflito com diretrizes superiores de segurança, permissões, ambiente ou do projeto, respeitar a restrição mais forte e registrar o motivo.

## 2. Contrato de acionamento

Comando curto:

> Aplicar PTSA v1.0 ao projeto [nome/repositório], com [N] ciclos, bancada adaptativa, foco [escopo], provas de antes/depois, proteção contra regressões e publicação somente após aprovação.

Exemplo de configuração para um orquestrador (especificação, não código executável):

```yaml
protocolo: PTSA
versao: '1.0'
alvo:
  repositorio: OWNER/REPO
  branch_base: main
  escopo: projeto_inteiro
  preservar: [funcionalidades_aprovadas, dados, identidade_visual, compatibilidade]
execucao:
  ciclos_alvo: 50000
  modo: adaptativo
  bancada: adaptativa
  semente: 42
  checkpoint_a_cada_ciclos: 250
  checkpoint_a_cada_minutos: 10
  janela_saturacao: 250
  tentativas_por_correcao: 3
  max_tempo_segundos: null
  max_custo: null
  parar_ao_saturar: false
  max_paralelismo: auto
validacao:
  baseline: obrigatoria
  teste_reproducao: obrigatorio_quando_aplicavel
  regressao: obrigatoria
  prova_visual: quando_aplicavel
  segunda_revisao: obrigatoria
  mutacoes_de_teste: somente_sandbox
publicacao:
  estrategia: branch_e_pull_request
  auto_merge: false
  publicar_se_aprovado: true
  dados_reais: proibido_por_padrao
  mudancas_destrutivas: requer_autorizacao
```

Campos opcionais ausentes usam defaults conservadores. `null` significa limite não especificado pelo solicitante, nunca autorização para extrapolar limites da plataforma ou gerar custos ilimitados. `auto` é limitado a recursos e permissões comprovados. O protocolo não deve bloquear por preferências não essenciais: adotar default e documentar. Solicitar intervenção apenas para permissões, risco, mudanças irreversíveis ou requisitos indispensáveis. A publicação requer acesso real ao repositório e autorização para escrever; a configuração não concede permissões.

## 3. Unidades de execução e contabilização

- **Ciclo de investigação:** unidade rastreável com alvo, estado de entrada, hipótese, ação/teste/análise efetivamente executado, evidência e resultado. É contado uma única vez quando seu desfecho e evidência forem registrados. Uma simples repetição textual, iteração vazia, agente simulado, prompt, linha de log ou operação aritmética não é ciclo.
- **Rodada de desenvolvimento:** conjunto de ciclos orientado a uma versão de entrada, com triagem, proposta de mudança quando justificada, teste e revisão. Pode fechar sem mudanças se nenhuma oportunidade comprovada for localizada. É contada separadamente.
- **Caso de teste:** execução de cenário identificável. Variações parametrizadas podem ser ciclos apenas se cada uma investigar hipótese/entrada identificável, produzir resultado próprio e cumprir a unidade acima; caso contrário, são somente casos de teste. Repetição intencional de cenário idêntico para estabilidade é registrada como repetição de teste, não como descoberta nova.
- **Tentativa de correção:** alteração candidata, inclusive falha, associada a um achado. Não infla a quantidade de ciclos.
- **Melhoria aprovada:** mudança que passa pelos critérios de aceitação e regressão. Um ciclo pode não produzir nenhuma melhoria; uma melhoria pode exigir muitos ciclos.

Contabilizar `solicitados`, `executados_validos`, `com_melhoria`, `sem_mudanca`, `reprovados`, `inconclusivos`, `bloqueados`, `duplicados_descartados`, `pendentes`, `rodadas` e `casos_de_teste`. Os resultados dos ciclos válidos (com melhoria, sem mudança, reprovado, inconclusivo, bloqueado após trabalho efetivo) são mutuamente exclusivos e somam `executados_validos`. Ciclos planejados ou bloqueados antes de qualquer execução não são válidos. `pendentes = max(0, solicitados - executados_validos)`; duplicados não entram no total. Contar melhorias únicas e publicações separadamente; um ciclo pode contribuir para mais de uma melhoria. Uma execução interrompida antes do registro não conta até ser concluída e deduplicada na retomada.

O número solicitado é um orçamento-alvo de ciclos efetivos, não garantia de que caberá em um chat. Não confundir 500 mil casos de fuzzing com 500 mil rodadas de desenvolvimento ou com 500 mil ciclos PTSA sem seus registros individuais. Se a interface só permitir uma parte, entregar o saldo e um checkpoint real. Nenhuma multiplicação por número de especialistas, CPUs, testes ou segundos.

## 4. Governança e bancada adaptativa

| Papel | Responsabilidade |
|---|---|
| Orquestrador | Detectar capacidades, definir escopo, dependências, orçamento, prioridades, checkpoints e estado. |
| Arquiteto | Estrutura, modularidade, contratos, acoplamento, extensibilidade e coerência. |
| Especialista de domínio | Validar regras reais do produto e requisitos funcionais. |
| Investigador funcional | Fluxos normais, limites, exceções, entradas inválidas e integrações. |
| Investigador adversarial | Testar estados raros, conflitos, combinações e uso inesperado dentro do ambiente autorizado. |
| QA e regressão | Reprodução, casos de teste, cobertura e critérios de aceitação. |
| Segurança e privacidade | Permissões, validação, segredos, dependências, isolamento e exposição de dados. |
| Desempenho e recursos | Medir latência, memória, CPU/GPU, concorrência e escalabilidade quando possível. |
| UX e acessibilidade | Fluxos, feedback, legibilidade, responsividade, teclado, contraste e acessibilidade. |
| Desenvolvedor | Elaborar alteração mínima e coerente, testes e documentação. |
| Auditor independente | Revisar provas, efeitos colaterais, falso positivo e decisão de aprovação. |
| Responsável por integração | Verificar diff, branch, histórico, build, release e publicação autorizada. |

A bancada adapta os papéis ao alvo. Jogos: física, malha, animação, colisões, renderização e jogabilidade. Banco de dados: SQL, integridade, planos, períodos, chaves e leitura segura. Visão: segmentação, robustez, conjunto de validação e métricas. Desktop: instalador, ícone, dependências, arquivos locais e empacotamento. Web: navegador, responsividade, navegação e API. Outros papéis são permitidos quando justificados.

Quando há agentes/processos distintos de fato disponíveis, registrar executor, identidade funcional, tarefas e resultados independentes. Quando há apenas um modelo, simular papéis como perspectivas separadas e identificar a revisão como **revisão por papéis no mesmo executor**, não como agentes autônomos independentes. Ferramentas determinísticas, testes e revisão cega de uma proposta aumentam a independência, mas não substituem um segundo executor real. Mudanças de alto risco exigem validação externa/independente real quando definida como requisito; se indisponível, manter candidata não publicada.

A mesa de ataque atua somente no software e nos ambientes expressamente autorizados. Não realiza ataques contra sistemas externos, dados reais ou infraestrutura de terceiros. Não deve expor segredos em relatórios.

## 5. Fase 0 — Preparação e linha de base

1. Localizar fonte verdadeira, branch, commit, documentação, dependências, ambiente, permissões e estado de trabalho. Não sobrescrever mudanças do usuário. Registrar repositório, hash e configuração inicial.
2. Ler diretrizes do projeto, funcionalidades existentes, versões aprovadas, problemas já conhecidos e testes. Criar inventário de recursos, telas, fluxos, integrações e restrições do escopo.
3. Identificar o que o executor realmente consegue fazer: leitura, edição, shell, build, navegador, GPU, emulador, ferramentas de teste, rede, agentes e Git. Classificar como executável, parcialmente verificável ou bloqueado.
4. Criar isolamento: cópia/branch de trabalho, fixtures, backups quando aplicáveis, dados sintéticos, armazenamento temporário, limites de recursos e ausência de credenciais reais desnecessárias. Não executar ações destrutivas em produção.
5. Executar testes existentes, build e cenários principais quando possível. Registrar comandos, versões, duração, saídas, erros, medições, capturas reais de telas e dados de referência quando relevantes. Registrar falhas preexistentes, sem atribuí-las a mudanças novas.
6. Definir critérios de aceitação objetivos, invariantes, tolerâncias, métricas, risco, recursos, sementes, orçamento e plano inicial. Se a linha de base não rodar, tratar como achado prioritário; não inventar comparação antes/depois.
7. Criar checkpoint inicial e fila de investigação. A fila deve abranger comportamento correto, casos extremos, riscos e possibilidades de melhoria, não apenas problemas já informados pelo usuário.

## 6. Fase 1 — Primeira rodada (descobrir e corrigir)

1. Distribuir componentes, funções e superfícies de teste entre os especialistas evitando duplicação, com área de cruzamento para descobrir falhas de integração.
2. Investigar código, configuração, dependências e fluxos reais. Procurar bugs atuais, bugs potenciais demonstráveis, caminhos sem saída, condições não tratadas, regressões, funcionalidades incompletas, desempenho e usabilidade.
3. Para cada achado, registrar identificador, versão/commit, componente, condição, comportamento esperado, observado, impacto, gravidade, confiança, hipótese de causa, reprodução, evidências e recomendação.
4. Deduplicar por causa, condição e comportamento, distinguindo sintomas de causas. Distinguir defeito confirmado, risco hipotético e oportunidade. Hipótese não é bug confirmado até haver evidência suficiente.
5. Priorizar bloqueadores e riscos antes de melhorias estéticas. Reproduzir o defeito em teste ou explicar por que não é reproduzível. Definir um caso de teste que falhe antes quando aplicável.
6. Desenvolver em branch isolada com alteração focal, causa raiz e compatibilidade. Não mascarar falha removendo funcionalidades, afrouxando teste, reduzindo cobertura ou escondendo exceções. Mudanças estruturais maiores exigem plano de migração e rollback.
7. Executar testes específicos, suites de regressão proporcionais ao risco, build e verificações de integração. Quando aplicável, executar a interface real, simular dados e medir desempenho sob condições equivalentes.
8. Entregar pacote de evidências antes/depois à bancada de validação. O auditor não aprova somente por narrativa do desenvolvedor.
9. Aprovar, reprovar, solicitar ajuste ou manter inconclusivo. Integrar apenas alteração aprovada, com documentação, teste e referência de evidência. Conservar a última versão estável para retorno.
10. Fechar a rodada com estado atualizado, fila remanescente e métricas. Novas descobertas vão à fila seguinte, não desaparecem.

## 7. Fase 2 — Rodadas seguintes (reinvestigação progressiva)

Reabrir a investigação sobre o commit estável mais recente. Especialistas revisam efeitos da mudança anterior, vizinhanças afetadas, integrações, novas condições e pontos que não tinham sido cobertos. Alternar estratégias e entradas; repetir achados já corrigidos somente para regressão ou estabilidade explicitamente identificada.

Para cada ciclo: selecionar alvo/hipótese inédita ou regressão justificada → executar investigação/teste → registrar evidência → classificar resultado → se houver achado, encaminhar à fila de correção → desenvolver e validar → atualizar estado quando aprovado → registrar e encerrar ciclo. A execução pode acumular investigações em lote dentro da rodada, mas a próxima rodada DEVE usar a versão integrada, não um snapshot obsoleto. Não aguardar 10 mil ciclos para corrigir um bloqueador confirmado.

As novas estratégias podem incluir análise estática, testes unitários, integração, ponta a ponta, testes de propriedades, fuzzing com sementes, testes metamórficos, mutação de testes em cópia isolada, matrizes combinatórias, carga, stress, ciclos de instalação e desinstalação, simulação e comparação visual. Selecionar técnicas apropriadas ao produto; não executar todos os tipos por obrigação se forem irrelevantes.

Quando não houver achados, variar entradas, limites, plataformas, sequência de estados, distribuição de carga, sementes ou superfícies realmente não cobertas. Não criar alterações cosméticas fictícias para justificar um ciclo. Ciclo sem mudança é válido quando evidencia investigação real. Ao atingir saturação, registrar e ampliar cobertura somente dentro do escopo ou encerrar conforme a política contratada.

## 8. Priorização e decisão

- P0: falha bloqueadora, corrupção de dados, risco grave de segurança ou inviabilidade do produto.
- P1: funcionalidade essencial quebrada ou regressão importante.
- P2: comportamento incorreto parcial, robustez, acessibilidade, desempenho relevante.
- P3: manutenção, otimização e experiência não bloqueadoras.
- P4: sugestão exploratória sem benefício comprovado; não implementar automaticamente sem critérios.

Dentro da mesma prioridade, ordenar por alcance, reprodutibilidade, confiança, impacto e esforço. Não trocar segurança ou correção por ganhos de velocidade. Uma melhoria de escopo grande pode ser fracionada em mudanças verificáveis. Se houver conflito entre melhorias, preferir invariantes e requisitos aprovados; se ainda existir trade-off importante, registrar e pedir decisão.

## 9. Portões obrigatórios e prova de melhoria

| Portão | Evidência exigida |
|---|---|
| G0 — Escopo | Requisito, autorização e componentes impactados. |
| G1 — Reprodução/benefício | Falha anterior reproduzida ou objetivo e baseline mensuráveis. |
| G2 — Correção | Diff, teste de aceitação e resultado posterior. |
| G3 — Regressão | Suites relevantes, invariantes e comparação com falhas preexistentes. |
| G4 — Segurança e qualidade | Revisão de riscos, compatibilidade, dados e build quando aplicável. |
| G5 — Auditoria | Revisor, evidência, limitações e veredito. |
| G6 — Integração | Commit candidato, estado limpo/esperado, validação do resultado integrado e possibilidade de rollback. |

Estados de portão: PASSOU, FALHOU, NÃO APLICÁVEL (justificativa), NÃO EXECUTADO/BLOQUEADO. Portão obrigatório não executado impede aprovação/publicação como melhoria validada. Uma análise estática pode ser útil, mas não comprova execução. Exceções relevantes exigem autorização explícita e rotulagem de candidato não validado; nunca transformar ausência de teste em sucesso.

Pacote mínimo por mudança: código/commit antes e depois; ambiente e versão; comando executado; caso/entrada/semente; esperado/observado; log e resultado; regressões; métricas quando pertinentes; evidência visual real quando o efeito é visual; decisão e limitações. Em desempenho, usar condições equivalentes, amostra repetida e estatística adequada (p.ex., mediana e p95), sem prometer significância não demonstrada. Comparar a mesma métrica, unidade, plataforma e carga. Usar tolerâncias registradas antecipadamente. Não inventar prints, logs, números ou resultados.

Quando o resultado anterior for irrecuperável, declarar o motivo e apresentar somente a evidência posterior, sem alegar comparação quantitativa. Se o teste depende de Windows, GPU, dispositivo ou interação não disponível, identificar explicitamente e fornecer comando/roteiro de reprodução para o ambiente correto. Teste headless, mock, simulação e interface real têm evidências distintas.

## 10. Política de não regressão

Preservar recursos aprovados, contratos, arquivos do usuário, histórico, identidade visual e plataformas no escopo. Não apagar um catálogo para simplificar o teste. Não reduzir funcionalidades para elevar a taxa de aprovação. Não alterar aparência, fluxo ou contrato aprovado sem critério e autorização quando a mudança for incompatível. Em projetos com várias bases/clientes, isolar ambientes e não misturar dados ou hipóteses. Em ferramentas de consulta somente leitura, manter o requisito de não executar alterações na base real.

Manter inventário comparável, testes de fumaça, testes da funcionalidade alterada e regressão por dependência/impacto. Fazer regressão ampla em checkpoints de integração e antes de release, conforme os recursos permitirem. Se surgir nova falha atribuída à mudança, bloquear integração ou reverter o candidato sem destruir trabalho anterior. Não fazer merge de candidatos concorrentes sem reexecutar os testes da combinação final.

## 11. Escalas de execução e estratégias

| Perfil | Ciclos-alvo | Aplicação sugerida |
|---|---:|---|
| Inicial | 10.000 | Mapeamento, defeitos conhecidos e cenários fundamentais. |
| Avançado | 50.000 | Variações de entradas, integrações e regressões ampliadas. |
| Intensivo | 100.000 | Robustez, estados raros, fuzzing e desempenho quando pertinentes. |
| Extensivo | 250.000 | Matrizes extensas de cenários e estabilidade de longo prazo. |
| Profundo | 500.000 | Campanha longa, com orquestração persistente, deduplicação, métricas e retomada. |

Os perfis são orçamentos, não certificados de qualidade. A cobertura efetiva depende da complexidade, custo de cada teste e disponibilidade de recursos. Ciclos de investigação, rodadas de desenvolvimento e casos de teste devem ser discriminados. Em alvos simples, 10 mil ciclos podem exceder as hipóteses úteis; não fabricar trabalho.

Para volumes elevados, um executor real local/CI deve usar filas persistentes, workers limitados, IDs únicos, sementes reproduzíveis, isolamento, cache por commit/ambiente/entrada, cancelamento, timeout por teste, monitoramento de disco/memória/CPU/GPU, rastreamento e agregação de logs. Paralelizar investigações independentes de um mesmo commit; serializar integração de mudanças conflitantes. Confirmar disponibilidade antes de usar agentes, serviços pagos ou GPU. Execução em chat é limitada aos recursos e tempo efetivamente disponibilizados; não há promessa de atividade após a resposta. A especificação não implementa esses recursos automaticamente.

## 12. Checkpoints, persistência e retomada

Estrutura recomendada, adaptável sem reorganizar o projeto inteiro:

```text
.ptsa/
  config.yaml
  runs/<run-id>/
    manifest.json
    baseline.json
    state.json
    cycles.jsonl
    findings.jsonl
    changes.jsonl
    evidence/
    checkpoints/
    report.md
```

`manifest` identifica protocolo, alvo, commits, escopo, orçamento, ambiente, executores e sementes. `state` guarda contadores, fila, versão estável, candidatos, portões, checkpoint, itens bloqueados e próxima ação. `cycles.jsonl` guarda um registro por ciclo. Evidências grandes ou sensíveis ficam fora do Git, em armazenamento autorizado; versionar manifestos, testes e relatórios sanitizados conforme política do projeto. Não registrar tokens, dados pessoais ou credenciais. Logs devem ter política de retenção/limite de tamanho.

Salvar checkpoint atômico a cada 250 ciclos ou 10 minutos (o primeiro que ocorrer), antes/depois de integração e em interrupção, quando houver executor persistente. Usar gravação temporária seguida de troca atômica, verificações de integridade e lock de escritor. Em retomada, validar versão do protocolo, estado, commit, dependências, pendências e ambiente. Detectar alterações externas; nunca sobrescrever trabalho do usuário. Reconciliar registros e deduplicar ciclos; testes em andamento são retomados/reexecutados sem dupla contagem. Não afirmar checkpoint se não foi criado.

Comando de retomada: `Retomar PTSA v1.0 do run [id], a partir do último checkpoint verificado, sem reiniciar a contagem e sem repetir achados encerrados, salvo regressão justificada.` Se o checkpoint não estiver acessível, declarar bloqueio e recuperar apenas estado verificável.

## 13. Estados e condições de encerramento

Estados de ciclo: planejado, em execução, encerrado com melhoria, encerrado sem mudança, reprovado, inconclusivo, bloqueado. Estados de achado: hipótese, reproduzido, priorizado, em correção, em validação, aprovado, reprovado, adiado, duplicado ou encerrado com justificativa. Estados de execução: em andamento, concluída por orçamento, concluída por saturação autorizada, pausada por limite, bloqueada ou cancelada. Esses estados não equivalem a aprovação de todo o produto.

Encerrar quando: atingir orçamento; o usuário cancelar; limite real de recursos/tempo/custo; risco impeditivo; falta de acesso; ou saturação autorizada. Saturação padrão: 250 ciclos válidos consecutivos sem novo achado acionável, sem P0/P1 pendente e sem superfície prioritária ainda não avaliada. A janela é parâmetro ajustável, não prova de ausência de bugs. Se `parar_ao_saturar: false`, diversificar enquanto houver alvos legítimos e recursos; se esgotados, pausar e declarar saldo. Não forçar ciclos vazios. Após 3 tentativas malsucedidas de uma correção, voltar à hipótese, registrar bloqueio e priorizar alternativa; não repetir indefinidamente.

## 14. Registro mínimo auditável

Exemplo de esquema (campos ilustrativos, não resultados executados):

```json
{
  "run_id": "<id>",
  "cycle_id": "<id-unico>",
  "round_id": "<id>",
  "input_commit": "<sha>",
  "scope": "<componente>",
  "role": "<especialista>",
  "executor": "<identidade-ou-modo>",
  "hypothesis": "<hipotese>",
  "action": "<comando-ou-analise>",
  "test_case": "<cenario-e-semente>",
  "expected": "<esperado>",
  "observed": "<observado>",
  "evidence": ["<referencia-verificavel>"],
  "finding_ids": [],
  "change_ids": [],
  "verdict": "<resultado>",
  "output_commit": null,
  "limitations": [],
  "duration_ms": null
}
```

Achados, mudanças, portões, evidências e decisões recebem seus próprios IDs e vínculos. Um registro deve permitir localizar a evidência real; não basta um texto dizendo 'testado'. Carimbos de data, hashes, códigos de saída e durações vêm do executor quando disponíveis, jamais de estimativas apresentadas como medição.

## 15. GitHub, integração e distribuição

1. Localizar repositório autorizado e confirmar branch base; não criar repos duplicados nem alterar outro projeto por semelhança de nome.
2. Usar branch de trabalho (`ptsa/<run-id>` ou convenção do projeto) e commits descritivos, relacionando achado, teste e evidência. Preservar histórico, sem force push.
3. Publicar branch/PR apenas se autorizado e depois dos portões definidos; não fazer merge direto em main por padrão. Se houver autorização expressa para integração direta, respeitar proteções, validar estado integrado e registrar commit real. Não contornar checks do repositório.
4. Manter versões anteriores, documentação e arquivos existentes. Atualizar changelog, manual, capturas reais e release quando afetados. Em desktop, preservar identidade visual, fluxo local, instalação e compatibilidade prometida; não substituir programa por mera página web. Não declarar instaladores ou binários aprovados em plataformas não testadas.
5. Fazer build/release somente com ferramentas e permissões reais. Registrar hash, plataforma, comando e resultado. Não informar commit, push, PR, download ou publicação sem confirmação do serviço/arquivo.
6. Se não houver escrita, produzir patch/artefato verificável quando possível e instruções de aplicação; declarar o que ficou local e o que não ocorreu.

## 16. Relatório final obrigatório

Apresentar ao usuário, sem omitir falhas:

- Projeto, repositório/branch, escopo, versões e commits inicial/final, período efetivo e recursos usados.
- Quantidade solicitada, válida executada, pendente, rodadas, casos de teste e distribuição de resultados. Separar agentes reais de papéis simulados.
- Inventário de achados por gravidade e situação; lista de correções aprovadas, reprovadas, adiadas e bloqueadas.
- Tabela de melhoria: ID, componente, antes, depois, evidência, testes/regressões, veredito e commit.
- Métricas comparáveis, capturas reais quando aplicáveis, limitações de ambiente, riscos residuais e decisões assumidas sem orientação explícita.
- Estado da publicação, PR/commit real, arquivos de evidência e checkpoint; motivo de encerramento e próxima ação concreta.

Modelo compacto:

```text
PTSA — RELATÓRIO DE EXECUÇÃO
Projeto / escopo:
Run ID / base / versão estável final:
Ciclos solicitados:
Ciclos válidos executados:
  com melhoria / sem mudança / reprovados / inconclusivos / bloqueados:
Ciclos pendentes / duplicados descartados:
Rodadas / casos de teste / melhorias únicas:
Bancada real ou por papéis:
Achados P0/P1/P2/P3/P4:
Testes executados, falhas preexistentes e novas:
Antes/depois e referências:
Mudanças aprovadas / rejeitadas / adiadas:
Publicação verificada:
Limites, decisões e riscos residuais:
Checkpoint / motivo de encerramento / próxima ação:
```

Nunca usar porcentagem de qualidade sem métrica definida. Percentual de execução = ciclos válidos executados / ciclos solicitados × 100, limitado ao alvo para a campanha. Taxa de sucesso de testes = aprovados / testes concluídos com veredito binário, reportando separadamente ignorados, bloqueados e inconclusivos. Não confundir essas taxas com ausência de defeitos.

## 17. Comandos rápidos para futuras conversas

- **Universal:** `Aplicar PTSA v1.0 ao projeto [nome], 50 mil ciclos, com bancada adaptativa, evidências e sem regressões.`
- **Específico:** `Aplicar PTSA v1.0 à funcionalidade [X] do projeto [nome], 10 mil ciclos, sem modificar funcionalidades externas ao escopo, salvo dependência justificada.`
- **Profundo:** `Aplicar PTSA v1.0 ao projeto [nome], 500 mil ciclos. Usar executor persistente se disponível, checkpoints e relatório auditável. Publicar somente melhorias validadas e autorizadas.`
- **Retomada:** `Retomar PTSA v1.0 do último checkpoint verificável do projeto [nome], preservando contagem e histórico.`
- **Diagnóstico sem edição:** `Aplicar PTSA v1.0 em modo somente leitura ao projeto [nome]; investigar, testar de forma não destrutiva e produzir fila de achados, sem alterar código nem publicar.`

Ao citar o protocolo, fornecer o caminho/URL do arquivo versionado ou garantir acesso ao seu conteúdo. O executor DEVE ler a versão indicada; não supor acesso a conversas anteriores. Se o arquivo não puder ser acessado, informar isso e usar somente a especificação disponível, sem inventar cláusulas. Revisões futuras devem atualizar versão e changelog, preservando semântica de contagem e rastreabilidade.

## 18. Pseudocódigo de referência (não executável)

```text
ler_protocolo_e_configuracao()
verificar_permissoes_e_capacidades()
restaurar_checkpoint_ou_criar_baseline()

ENQUANTO houver_orcamento_e_condicoes_seguras:
    abrir_rodada(commit_estavel)
    selecionar_hipoteses_e_cenarios_por_especialistas()
    executar_investigacoes_isoladas_e_registrar_ciclos_validos()
    deduplicar_e_priorizar_achados()
    PARA cada_achado_priorizado dentro_do_orcamento_de_recursos:
        reproduzir_e_definir_criterios()
        elaborar_candidato_e_testes()
        executar_portoes()
        SE todos_portoes_obrigatorios_passarem:
            integrar_candidato_e_verificar_resultado_integrado()
            SE verificacao_integrada_falhar:
                restaurar_ultima_versao_estavel()
            SENAO:
                promover_commit_estavel_e_registrar_melhoria()
        SENAO:
            preservar_estavel_e_registrar_reprovacao_ou_bloqueio()
    fechar_rodada_e_checkpoint()
    reavaliar_saturacao_limites_e_novos_alvos()

salvar_estado_e_relatorio_real()
publicar_se_autorizado_e_validado()
```

O orquestrador deve reservar IDs de ciclos sem ultrapassar o orçamento; fechar ciclos relacionados a correções com desfecho auditável antes de contabilizá-los como melhoria; se não couber trabalho adicional, registrar pendência e salvar checkpoint. Publicação é operação separada, não condição para contar uma investigação válida.

## 19. Limites desta especificação

Este arquivo é uma norma de trabalho e um contrato para assistentes e futuros orquestradores. Não é um motor de automação instalado, não cria agentes reais por si só, não garante acesso ao GitHub, execução em background, recursos de hardware ou ausência de bugs. Para execução prolongada, implementar um runner local/CI que respeite esta norma e produzir provas verificáveis. Uma sessão de chat pode executar somente o que seus recursos efetivamente permitem. Não alegar cumprimento de ciclos não executados, nem simular atividade futura como se fosse trabalho realizado.

## Changelog

- **1.0 (14/12/2026):** criação do protocolo, bancada adaptativa, unidades contabilizáveis, validação, regressão, GitHub, checkpoints e relatórios.
