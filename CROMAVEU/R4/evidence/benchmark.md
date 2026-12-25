# CROMAVEU — benchmark pré, durante e pós-mineração

## Método
Dez pedidos de design escritos previamente, sem feedback nem treino. Gabarito congelado SHA-256 f01b9cf7b23dd05e5b4996d73803725d67bc223da14b6fa8d090b866f165ea8b. R4 isolado partiu de cópia pré-lote, com um registro CCS ativo; referências anteriormente analisadas no R3 foram processadas em replay controlado, sem apagar o banco original. Triagem: somente três referências web aprovadas. Quatro registros históricos ficaram em quarentena na cópia R4. As 10 chamadas neurais e 10 planos simbólicos em cada fase usaram a API real; plano recebeu intenção conhecida, sem rótulos de restrição. Nenhum feedback, pesos ou promoção. Durante: 10/10 pedidos iniciaram enquanto a mineração real estava ativa, com 2/3 referências concluídas e 1 em curso. Todas as consultas foram bem-sucedidas. Não se trata de avaliação universal de inteligência ou qualidade estética.

## Resultados

| Métrica | Antes | Durante | Depois |
|---|---:|---:|---:|
| Intenção neural | 8/10 | 8/10 | 8/10 |
| F1 micro de restrições neurais | 68,97% | 68,97% | 68,97% |
| Guardião explícito (acerto exato) | 10/10 | 10/10 | 10/10 |
| Preservações capturadas pelo guardião | 9/9 | 9/9 | 9/9 |
| Intenção lexical | 2/10 | 2/10 | 2/10 |
| F1 micro lexical | 71,79% | 71,79% | 71,79% |
| Plano que contém todas as restrições obrigatórias esperadas | 7/10 | 7/10 | 7/10 |
| Sem promoção automática | 10/10 | 10/10 | 10/10 |
| Referências ativas analisadas | 1 | 3 | 4 |
| OCR | 96 | 670 | 709 |
| Regiões | 141 | 639 | 698 |
| Entradas da paleta | 8 | 24 | 32 |
| Recibos de cada uma das quatro fábricas | 1 | 3 | 4 |
| Hipóteses metacognitivas | 1 | 5 | 7 |
| Grafo (nós/arestas) | 119/177 | 119/177 | 119/177 |
| Feedback / mudança de pesos | 0/0 | 0/0 | 0/0 |
| Duração da bateria | 15,318s | 15,516s | 15,131s |

Lote de mineração: 3/3 referências em 35,54s; 0 erros fatais; 1.194 pontos (+613 OCR, +557 regiões, +24 entradas de paleta); uma abstinência de contorno CROTA preservada. Hipóteses não confirmadas. Respostas neuronais e planos iguais aos iniciais nos dez testes de cada etapa. Modelo e conteúdo do grafo com SHA idênticos. 30 novos empregos de teste são somente registros de consulta.

## Interpretação
O banco de **observações** cresceu; habilidade de inferência/planejamento **não apresentou melhoria** nestes testes. O modelo neural congelado lê pesos/configuração, não recupera os itens minerados. O roteador simbólico lê seu grafo, que também não mudou. Assim, não há evidência de transferência causal da mineração para a solução dos pedidos. Não houve medição de qualidade de design final ou teste estatístico; a amostra é pequena, os 10 pedidos são fixos para comparação causal.

## Lacunas
A01: plano omite paleta em enumeração de marca/paleta; A02: plano omite estrutura em "sem alterar" e classificador neural confunde ajuste com redesenho; A10: plano omite nome/layout em enumeração; A09: neural classifica conflito como anotação, mas a proteção se abstém corretamente. Sugestão técnica: integrar recuperação de evidência validada ao plano e testar com rubrica e holdout independente, sem promover modelo/hipótese automaticamente.
