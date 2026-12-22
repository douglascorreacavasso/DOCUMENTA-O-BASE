# ÁGORA — triagem de experimentos fictícios R08

Candidata opt-in e isolada. Estima, em experiências de laboratório, a frequência em que metade ou mais das entidades bancárias **fictícias** falham dentro do simulador. Também sugere qual simulação já disponível na lista vale repetir pela incerteza. Não muda parâmetros de política ou regras automaticamente, não usa dados do mundo real, não é avaliação de crédito, recomendação econômica ou financeira, nem suporte a negociação.

Usa `systemic.js` da V0.6.0 publicada no DOCUMENTA-O-BASE. A memória limitada retém resultados realmente simulados, por cenário e sementes distintas, e exporta um grafo de evidências do próprio laboratório; não integra um grafo persistente do produto. Usa vizinhos do mesmo regime do simulador, suavização da frequência e uma faixa que engloba os intervalos de Wilson dos vizinhos. Essa faixa é um **diagnóstico heurístico**, não intervalo de confiança calibrado para cenário novo. Abstém se os vizinhos forem distantes, insuficientes ou incompatíveis; não há suporte a topologia fora do anel original. Variaram tamanhos do anel, não famílias de redes.

## Resultado

Treino com 90 cenários × oito sementes. Reserva com 36 grupos, sem reuso de tamanho de anel, intensidade de choque ou sementes do treino. Referência em cada grupo: 12 sementes nativas independentes. Baseline forte: piloto nativo de quatro sementes, separado da referência. O candidato usa esse mesmo piloto somente nas abstenções.

| Indicador | Piloto nativo | Candidato com fallback |
| --- | ---: | ---: |
| Brier, menor é melhor | 0,122685 | 0,113198 |
| Pilotos na reserva | 144 | 100 |
| Grupos estimados sem piloto | 0 | 11 de 36 |

25 abstenções. A faixa conteve a frequência observada nos 11 grupos estimados, mas o tamanho da amostra e a seleção impedem alegar calibração. As 720 simulações iniciais de treino **não** entram na contagem de pilotos da reserva; não se comprovou economia total. Os 1.298 resultados de auditoria nativa passaram, incluindo a verificação de comparação pareada. Validado ainda: opt-out, sementes repetidas rejeitadas, topologia não suportada, duplicação de cenário bloqueada e memória congelada no holdout. A sugestão aponta só para repetir um ensaio fictício.

Para reproduzir: `node bancada.cjs` neste diretório, com o JS original no pai. Node 24.24.0 Linux. [Evidência por grupo](resultado.json). Não houve validação fora do anel fictício, homologação de UI, Windows, pacotes, outras bancadas, nem promoção.
