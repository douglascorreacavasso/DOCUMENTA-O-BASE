# Rodada 13 — Gestos didáticos offline e avaliação pedagógica

Pesquisa de referência, não execução de projeto. Dados de ensaio exclusivamente sintéticos; não importados em grafo vivo, nenhum treinamento, nenhum acesso a pessoas, biometria, câmera, contas, sistemas reais ou operação externa. Nenhum código, figura ou corpus de terceiros reproduzido. Hipóteses e testes não comprovados.

8 fontes primárias únicas nesta rodada.

### MediaPipe Pose Landmarker
Fonte: https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker

- **Observação:** Distinção de coordenadas de imagem e mundo orienta contrato explícito de unidades e visibilidade.
- **Limites:** Não mede competência nem identifica pessoa; nada de câmera real.
- **Mapeamento e teste proposto:** Validador de pontos sintéticos: trocar unidades e omitir ponto; rejeitar série inválida.
- **Hipótese não comprovada:** Separar unidade e confiança evita pontuação enganosa.
- **Programas:** VISAMOVI, QUÍRON
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### MediaPipe Hand Landmarker
Fonte: https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker

- **Observação:** Os pontos por imagem e coordenadas relativas são saídas diferentes; preservar metadados de referencial.
- **Limites:** Sem identidade, características biométricas ou medida física; dados artificiais.
- **Mapeamento e teste proposto:** Teste de mão desenhada: espelhamento e ponto ausente devem ter estados distintos.
- **Hipótese não comprovada:** A descrição explícita de referencial reduz erros de comparação de gestos didáticos.
- **Programas:** VISAMOVI, OFÍCIO
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### MediaPipe Gesture Recognizer
Fonte: https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer?tab=Python

- **Observação:** Classe do gesto e coordenadas não são o mesmo resultado; possibilidade de categoria desconhecida deve permanecer explícita.
- **Limites:** Somente gestos benignos de desenho; nenhum comando externo.
- **Mapeamento e teste proposto:** Classificador de fichas artificiais: caso desconhecido permanece sem decisão, não completa exercício.
- **Hipótese não comprovada:** Abstenção evita aprovar tarefa ambígua.
- **Programas:** VISAMOVI, OFÍCIO
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### ProbPose, CVPR 2025
Fonte: https://openaccess.thecvf.com/content/CVPR2025/papers/Purkrabek_ProbPose_A_Probabilistic_Approach_to_2D_Human_Pose_Estimation_CVPR_2025_paper.pdf

- **Observação:** A avaliação distingue pontos fora do enquadramento de outras previsões inválidas; uma coordenada sozinha é insuficiente.
- **Limites:** Sem replicar modelo, imagens ou benchmark; somente geometria sintética.
- **Mapeamento e teste proposto:** Gerar pontos fora do quadro e pontos omitidos, expor ambos no relatório.
- **Hipótese não comprovada:** Separar indisponibilidade e erro pode melhorar feedback.
- **Programas:** VISAMOVI, QUÍRON
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Patterson, Carter e Hansen (2013), feedback
Fonte: https://pubmed.ncbi.nlm.nih.gov/24054895/

- **Observação:** Retenção e transferência são desfechos diferentes da aquisição; desenho da prática deve declarar quem escolhe feedback.
- **Limites:** Não extrapolar estudo para pessoas, diagnóstico ou prescrição.
- **Mapeamento e teste proposto:** Agenda sintética com escolhas de feedback, teste isolado pós-prática e tarefa inédita.
- **Hipótese não comprovada:** A avaliação separada reduz confusão entre progresso imediato e retenção.
- **Programas:** QUÍRON, OFÍCIO
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Estudo de distribuição da prática (2000)
Fonte: https://www.sciencedirect.com/science/article/pii/S016794570000021X

- **Observação:** Desempenho imediato e em avaliação posterior podem divergir; duração e calendário são parte da condição experimental.
- **Limites:** Não prescrever intervalo ótimo nem copiar material; resumo científico somente.
- **Mapeamento e teste proposto:** Calendário simulado com janela posterior e registros ausentes; ausência não vira nota zero.
- **Hipótese não comprovada:** O registro temporal explícito possibilita comparar retenção.
- **Programas:** QUÍRON, OFÍCIO
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Müssgens e Ullén (2015)
Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC4656827/

- **Observação:** A vantagem de prática variada observada deve ser interpretada segundo o tipo de transferência avaliada.
- **Limites:** Não generalizar efeito nem reproduzir corpus experimental.
- **Mapeamento e teste proposto:** Tarefas de encaixe de figuras com sequência familiar e nova, métricas separadas.
- **Hipótese não comprovada:** Separar transferência geral e específica evita atribuir ganho universal.
- **Programas:** QUÍRON, OFÍCIO
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Estudo de frequência de feedback
Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC1780106/

- **Observação:** Frequência de feedback pode modificar desempenho de prática e posterior retenção em sentidos diferentes.
- **Limites:** Sem eficácia pessoal ou clínica; sem copiar tarefas do estudo.
- **Mapeamento e teste proposto:** Simular séries de erro e frequência de feedback; comparar janelas sem concluir causalidade.
- **Hipótese não comprovada:** Um painel que separa os períodos evita escolher um método só por acerto imediato.
- **Programas:** QUÍRON, OFÍCIO
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.
