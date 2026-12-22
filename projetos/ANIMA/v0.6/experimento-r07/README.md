# ÂNIMA — triagem contextual de retarget R07

Candidata separada, baseada na fonte autocontida de [ÂNIMA V0.6](../ANIMA-previa.html) no DOCUMENTA-O-BASE. A edição modular V0.6 e o instalador não foram usados ou substituídos. Para repetir, execute `node bancada.cjs` dentro desta pasta (testado em Node 24.24.0). A bancada carrega os módulos reais de exportação GLB, importação, retarget, pose e detecção discreta da prévia, sem reimplementar o pipeline.

A memória de laboratório tem opt-in, episódios deduplicados e pesos suavizados por perfil/escala. Sugere apenas uma escala para **conferência** e não altera clipes do usuário, editor, renderizador ou salvar projetos. Quando não há boa alternativa, devolve escala nativa. Não processa pessoas reais.

## Validação

Treino com 12 pares de rig/clipe completos. Reserva com 8 pares completos: proporções e seeds diferentes do treino; uma família humanoide e uma quadrúpede aparecem em ambos, portanto não há evidência de generalização para novas famílias. Cada candidato foi processado por exportação/importação GLB genuína, retarget e skinning em 13 quadros. Apoios marcados explicitamente no clipe sintético. A altura de referência do pé vem da pose do rig; deslizamento é deslocamento horizontal entre quadros rotulados de apoio, em proporção à altura do corpo. Não é leitura do ponto da sola.

- **8/8 abstenções**. Custo composto médio **1,06436** para escala nativa, candidato e oráculo offline de três escalas que preservam pelo menos 65% do movimento. Nos clipes de reserva moderados, as escalas tiveram saídas equivalentes para as medidas: não havia ganho para aprender.
- Distância média dos marcadores ao piso **0,00209** e deslizamento médio **0,00397** da altura do rig. O detector contou cruzamentos nos 13/13 quadros por clipe; média **1.880,25** pares por clipe. Malhas sintéticas tubulares podem conter cruzamentos anteriores ao retarget. São cruzamentos discretos, não prova de penetração volumétrica, profundidade, novo defeito ou CCD.
- Em dois clipes de estresse, a escala 0,45 reteve somente ~46,6% do movimento e não eliminou cruzamentos. Isso confirma que os parâmetros realmente afetam o retarget sob carga; restringir o movimento não constitui correção.
- Teste verificou abstenção fora dos perfis, rejeição de apoio ausente, deduplicação e ausência de escrita na reserva. Sem promoção, sem rede neural nova, sem homologação de UI, Windows, personagens externos ou movimentos reais.

[Detalhes numéricos por clipe](resultado.json) · [log de execução](testes.txt).
