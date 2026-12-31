# Registro de avanço pela nuvem — 31/12/2026 — lote A

Escopo: três melhorias isoladas, uma revisão de projeto externo e seu registro.
Nenhuma instalação física, promoção, merge à branch principal, alteração de perfil,
execução de impressão ou treinamento neural. A verificação concentra-se em
recibos nativos e fixtures fictícias; não implica previsão, compatibilidade
científica ou homologação global dos aplicativos. As demais frentes têm
registros independentes; não são contabilizadas neste lote.

| Projeto | Base e avanço | Provas |
|---|---|---|
| MRC | Branch varredura 644f66a; validação canônica e revisão da receita, contrato de estágios e integridade do artefato externo; evidência externa não vira conclusão nativa. | [PR 8](https://github.com/douglascorreacavasso/MRC/pull/8), [CI](https://github.com/douglascorreacavasso/MRC/actions/runs/53010320183). 5/10 base → 10/10 candidato. |
| ASTRAL | Main 5.7.1 f76b989; data UTC completa, carry de minutos, segundos históricos e aviso de hora civil inexistente. Motor de posições mantido. | [PR 2](https://github.com/douglascorreacavasso/ASTRAL/pull/2), [CI](https://github.com/douglascorreacavasso/ASTRAL/actions/runs/53010333461). 1/8 base → 8/8 candidato. |
| MYSITE | Master 4fd88fa; 24 destinos intactos, busca por alternativas, pontuação, limpar, aviso de vazio, Escape e restauração da busca. Cache shell atualizado; notícias não alteradas. | [PR 2](https://github.com/douglascorreacavasso/MYSITE-1.0/pull/2), [CI](https://github.com/douglascorreacavasso/MYSITE-1.0/actions/runs/53010238866). 3/11 base → 11/11 candidato Node, oito casos browser executados pela CI. |
| Decepticon | Fork de BitterSecurity/Decepticon, commit [a2b83cc](https://github.com/douglascorreacavasso/Decepticon/commit/a2b83cc3acfe2be96b1b4e2a3fb588fd2cb9b829), versão declarada 2.2.2. Revisão documental de segurança/privacidade apenas. | [Telemetria](https://github.com/douglascorreacavasso/Decepticon/blob/a2b83cc3acfe2be96b1b4e2a3fb588fd2cb9b829/TELEMETRY.md), [Segurança](https://github.com/douglascorreacavasso/Decepticon/blob/a2b83cc3acfe2be96b1b4e2a3fb588fd2cb9b829/SECURITY.md). Sem execução, alteração, integração ou ampliação ofensiva. |

## Aprendizados defensivos

- A origem documenta defaults de consentimento diferentes entre a instalação
  interativa CLI e um Desktop novo; a própria documentação adverte que texto
  sensível pode permanecer mesmo após mascaramento. Não presumir configuração
  real a partir do método de instalação. Não publicar dados de usuário.
- MRC: verificar SHA real de conteúdo e evidência atribuída à revisão correta.
  JSON duplicado/não finito e estágio ausente não podem inflar progresso.
- ASTRAL: a data civil e a data UTC podem divergir em um dia; datas e fusos
  históricos pedem apresentação precisa e rótulo de estimativa quando a hora
  local não existe. A leitura astrológica continua simbólica.
- MYSITE: instrução de interface e comportamento devem corresponder, com
  regressões da busca e de seu retorno de foco.

## Estado

29 casos locais passaram nos candidatos (10 + 8 + 11; estes não são novas
capacidades nem novos motores). GitHub Actions confirmou os três workflows
isolados, incluindo Node e teste de navegador Chromium do MYSITE; não contar
o mesmo caso duas vezes como teste distinto só porque rodou em dois ambientes.
Os PRs permanecem candidatos; arquivos principais e perfis físicos preservados.
A homologação nativa Windows, integridade do perfil real e publicação/instalação
continuam etapas separadas.
