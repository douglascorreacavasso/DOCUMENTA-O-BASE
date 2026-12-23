# MOTRIZ — roteiro de auditoria e evolução em camadas 0–7
23/12/2026 · candidato de documentação, sem instalação ou ativação automática

## Inventário e escopo
Uma análise estrutural de dois levantamentos privados (2.305 linhas de árvore, catálogo complementar) reconciliou os totais **46 tecnologias de referência, 154 receitas de integração em sete camadas e 105 destinos**, com a base pública MOTRIZ e um inventário federado sanitizado. Não se reproduz aqui a árvore integral, paths, código de terceiros, mídias, dados de projetos privados ou instruções operacionais específicas. As receitas completas ficam disponíveis somente para o responsável pelas provas.
 
| Camada | Quantidade | Critério mínimo / produto do gate |
|---|---:|---|
| 0, referência tecnológica e novos núcleos | 46 estudos; 26 núcleos + 10 composições relatados | origem autorizada, licença revisada, contrato tipado, implementação própria ou adaptador, teste isolado positivo/negativo e hash. Teste no Windows separado. |
| 1, motores base | 20 | contrato/pin de cada base e prova de adaptação dos filhos; fallback declarado. |
| 2, subprogramas | 26 | pequenas capacidades isoladas, entradas/saídas versionadas, unidades e limites; prova independente. |
| 3, motores compostos | 24 | todos os filhos aprovados, comparativo A/B e orçamento de recursos; API anterior preservada. |
| 4, capacidades | 38 | percurso ponta a ponta com fixture própria e reversão; erros explícitos. |
| 5, programas evoluídos | 34 | integração em staging no destino, regressão real e canário, sem instalação automática. |
| 6, ecossistemas | 9 | dois ou mais programas ligados, falha parcial, idempotência e recuperação; sem transação real. |
| 7, fluxos integrados | 3 | homologação fim a fim, prova de autorização, revisão humana antes da produção. |

**Ordem obrigatória:** 0 → 1 → 2 → 3 → 4 → 5 → 6 → 7. O gate exige recibo individual de cada requisito anterior ou bloqueio documentado que exclua explicitamente seus descendentes. Um bloqueio nunca equivale a aprovação; a etapa superior só admite ramos independentes comprovadamente liberados. Não fundir programas ou substituir a versão ativa por uma candidata.

### Resultado da análise de dependências
487 arestas de dependência nas 154 receitas (nomes exatos normalizados): 271 apontam para outra receita de camada anterior; 216 apontam para tecnologia, programa ou capacidade-base que exige resolução de identidade/versão. Nenhuma referência exata para mesma camada ou camada futura. Isso é validação estrutural do inventário, **não prova funcional**. As 216 arestas pendentes não podem ser tratadas como se seus contratos ou versões estivessem comprovados. 105/105 destinos têm fila de primeira prova definida; 836 encaixes diretos preexistentes foram contabilizados (não significam integração instalada). 

## Reconciliar catálogo antes de inventar
- Base pública observada no MOTRIZ: 344 slugs distintos e 409 versões. O inventário federado local informou 610 slugs e 680 contratos; 587 slugs e 645 variantes descritos no extrato sanitizado. Números são retratos distintos, não somáveis.
- O levantamento cita 130 nomes únicos: 20 da 0.4.0, 74 da 0.5.0 e 36 do nível 0. Os 20 e os 74 correspondem a nomes/IDs desses metadados locais. Dos 36 recentes nenhum foi localizado por igualdade normalizada no extrato de 587; a conferência independente do responsável pelas provas confirmou 0/36 também nos 610 nomes/IDs completos. Não é afirmação de ausência de código. O relato de provas cloud continua histórico e não comprova incorporação local.
- **Não reconstruir os 36:** localizar artefatos originais, verificar código/licença/hash e recibos; reaproveitar a versão existente; reexecutar provas nativas no staging. Se artefato ausente, marcar bloqueio, não simular registro.
- Critério de deduplicação: slug e nome normalizado + fingerprint de contrato/origem; examinar capacidades, entradas e saídas de variantes e medir equivalência com motor mais próximo. A mesma função com nome novo não é novo motor.

## Prioridades da próxima camada 0
Quatro lacunas **já previstas** do medidor universal: áudio PCM com unidade e flags de silêncio/clipping; cronologia vídeo baseada em timestamps; imagem por regiões/máscara; erro 3D com escala/topologia/cobertura. Não contam quatro novos IDs separados; implementar como capacidades/adaptadores do contrato existente. Testar em dados autorais de referência com erro tolerado explicitamente e entradas inválidas. Integrar áudio antes de declarar compreensão de música; tempo medido antes de declarar FPS.

O levantamento identificou oito **candidatos novos provisórios**, sem colisão exata de slug/nome em consulta ao catálogo federado completo. A triagem de metadados foi realizada também por capacidade e contraste com contratos próximos; não prova novidade algorítmica mundial ou ausência de implementação ainda não descrita. Nenhum destes oito foi implementado nesta auditoria. Revisão de equivalência no código/fingerprint vem antes de qualquer registro.

| Candidato | Distinção do contrato | Primeira prova |
|---|---|---|
| REFERENCIAL | Compor referenciais/transformações com unidade e propagação de incerteza; não é segmentador nem reconstrução. | Grafo de poses sintético com erro conhecido, ciclo inconsistente, matriz inválida e unidade mista. |
| CONCORDIA | Discordância de anotadores, adjudicação e trilha de rótulos sem sobrescrever original; não treina classificador. | Duas ou três anotações sintéticas independentes, classe rara, empate preservado. |
| DIAFRAGMA | Separação de datasets por grupo/tempo/hash, embargo e análise de vazamento; não estima efeitos nem escolhe estratégia. | Duplicações e registros temporais implantados; zero vazamento permitido no split. |
| SELADOR | Idempotência e ordenação de eventos declarativos com recibo; não realiza operações externas. | Mil replays, conflito de chave, alteração incompleta e lacuna; um único efeito lógico. |
| LACUNA | Mapa de lacunas e sobreposição de fragmentos com integridade; não recupera disco nem adivinha bytes. | Fragmentos autorais truncados e contraditórios, 100% lacunas identificadas. |
| CARTORIO | Integridade de evidência e relações versionadas no grafo; não presume verdade ou liga automaticamente nós. | Hash stale, órfãos e contradição em fixture sintética, zero promoção automática. |
| FOLGA | Intervalos e acúmulo de tolerância em cadeias dimensionais; não promete resistência ou fabricação real. | Pior caso comparado à enumeração de extremos; dimensão inválida, sem aprovação de folga negativa. |
| MANDATO | Avaliação declarativa da autorização escopo/ação/destino/expiração; não concede credencial ou acesso. | Escopo indevido, expirado e revogado recusados; zero operações reais. |

Seis composições em fila (não novos núcleos): medição multimodal calibrada; caderno de prova reproduzível; execução idempotente e autorizada em fixture; acervo curado; auditoria metrológica de montagem; timeline áudio-vídeo com medida. Uma adaptação visual nodal PLAYER–RIP existente deve ser registrada em vez de clonada, conforme [branch candidata PLAYER](https://github.com/douglascorreacavasso/PLAYER---criar-jogos/tree/candidate/player-f6-rip-qa17). A prova de contrato não prova gameplay no Unity.
 
Os primeiros consumidores potenciais são as ferramentas de visão/captura, fabricação digital e jogos; em seguida edição de áudio/imagem/vídeo, pesquisa/fábricas e aplicações comerciais, todos com roteiro seguro e fixtures próprias. Propostas de pesquisa, teste financeiro e processo de publicação permanecem ambientes simulados, não transações reais.

## Recibo mínimo para qualquer aprovação
`motor_id, versão, hash_fonte, fingerprint_contrato, versão_dependências, métricas, critérios, seed, conjunto_de_teste, tempo/memória, ambiente, resultado, licença/origem, limites`. Usar contrato do MOTRIZ e executores isolados. Negativos devem rejeitar entradas inválidas de forma controlada; não executar módulos externos sem aprovação, não aceitar dados secretos, não expor paths privados, não mover instalação. Provas de Windows e integração real são etapas próprias. 
