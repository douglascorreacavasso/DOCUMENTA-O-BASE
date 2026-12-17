# ONÍRIA V0.7 — Rodada 1/5 — RSSM próprio em CPU
17/12/2026. Autor e idealizador: Douglas Corrêa Cavasso. Complemento cumulativo, sem alterar a [ficha mestre](../../ONIRIA.md) nem o [registro V0.6](ONIRIA-V06.md). Estado: candidato experimental, não homologado.

## Implementação e contorno de dependências
Preservada V0.6 e 55 testes. `mini_env.py` implementa subconjunto da API Gymnasium: reset(seed, options), step de 5 valores, observation_space, action_space, seed/sample/contains/close. Três ambientes próprios: OniriaGrid-v0 (5×5), OniriaMaze-v0 (barreira), OniriaContinuous-v0 (estado e ação contínuos). Troca em uma linha entre make('OniriaGrid-v0', backend='internal') e backend='gymnasium' mediante gym_backend.py, que registra os ambientes com espaços reais quando disponível. Não é substituto integral do Gymnasium; backend externo não instalado/testado. Treinador atual só no Grid simples de 4 componentes/4 ações discretas.

`rssm.py`: 43.579 parâmetros no conjunto modelo/ator/crítico, PyTorch 2.10.0+cpu, encoder MLP, GRU 48, latente gaussiano 12, prior/posterior, decoder, predição de recompensa e continuação, KL, replay sequencial mascarado. Actor-critic categórico treinado em imaginação latente de horizonte 10, sem consulta ao simulador nessa atualização; não é DreamerV3 upstream nem reprodução integral do artigo. Upstream tem diferenças de representação e perdas. 14ª bancada de leitura de métricas, curva e histórico; treino via CLI.

## Avaliação real do treino no simulador sintético
Seed 73, 180 episódios aleatórios iniciais, 24 episódios coletados por ciclo, 65 atualizações/ciclo. Total 13 ciclos, 492 episódios de treino, 8.590 transições no replay, 845 atualizações. Avaliação gulosa em 64 episódios com mesmas seeds 10000–10063, quatro posições iniciais e alvo fixo; recompensa moldada por progresso, custo de ação e chegada. Baseline uniforme aleatório: -0,28625 retorno médio, 9/64 sucessos. Política inicial: -0,425625, 0/64.
| Ciclo | Retorno médio | Sucessos |
|---:|---:|---:|
| 0 | -0,425625 | 0/64 |
| 1 | -0,423281 | 0/64 |
| 5 | -0,338906 | 0/64 |
| 6 | 1,785469 | 64/64 |
| 10 | 1,785469 | 64/64 |
| 13 | 1,785469 | 64/64 |

Fase 1: 650 updates, 48,73 s medidos; fase 2 retomada em outro processo: 195 updates, 13,59 s. Checkpoints incluem pesos, três otimizadores, replay, RNG e histórico; carga weights_only=True, gravação atômica. Recarga produziu os mesmos 64 retornos exatamente em ambas as fases. Continuação de 3 ciclos manteve retorno e sucesso. Teste de retomada compara perda e parâmetros de modelo/ator/crítico exatamente após atualização. Evidência de continuidade nesse domínio, não ausência universal de esquecimento; uma seed de treino, não generalização em mapas inéditos. Maze/Continuous testados quanto à API, não quanto à aprendizagem neural. Dados brutos em RSSM-V07.json, RSSM-V07-PHASE1.json e RSSM-V07-EPISODIOS.csv; curva PNG no pacote local.

## Testes e integração
68/68 unitários (55 anteriores + 13 novos), HTTP real de métricas/curva e regressão V0.6, sintaxe JS válida, 14 abas renderizadas offline com respostas reais da API, 0 erros JS observados. Chromium continua bloqueando navegação HTTP local; cliques e servidor não homologados ponta a ponta. Windows: receita atualizada, EXE/MSI não compilado. Nenhuma atuação física.

DreamerV3 dos autores: https://github.com/danijar/dreamerv3. `dreamer_upstream.py` launcher isolado e `dreamer_bridge.py` convertem contrato Gymnasium para legado Gym do FromGym (terminal separado de truncamento); testes locais da ponte e comando, execução upstream não validada. Windows nativo para ambientes: py -3.11 -m pip install "gymnasium>=1.0,<2" "minigrid>=3,<4" "mujoco>=3,<4". Para upstream JAX CUDA usar WSL2/Linux, checkout upstream e venv Python 3.11 separado; python -m pip install -U -r requirements.txt e python -m pip install 'numpy<2' 'gym==0.26.2' 'gymnasium>=1.0,<2' 'minigrid>=3,<4' 'mujoco>=3,<4'; pip check. Fonte: https://docs.jax.dev/en/latest/installation.html. Guia completo DREAMERV3-UPSTREAM-V07.md no pacote, não prometer compatibilidade até smoke test local.

## Entrega e próximos portões
Pacote local ONIRIA-v0.7-candidato.zip SHA-256 6c9681a8a5ee499efa9a572b62690e80e722445f2e95a508862e4c0293e1c532. Repositório ONIRIA próprio não encontrado em busca autenticada; ferramenta de criação indisponível; código/release não publicados. Este registro é somente documentação. Próxima prioridade rodada 2/5: motor físico, ambiente contínuo com aprendizagem e validação, antes de visual e integração CAIN. Ainda pendentes: DreamerV3 upstream efetivo, múltiplas seeds, física externa, percepção, calibração, integrações, instalador Windows, rollback e auditoria PTSA. Não declarar projeto finalizado.
