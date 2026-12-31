# VISAMOVI — rodada 13

Pesquisa de referência, não execução de projeto. Dados de ensaio exclusivamente sintéticos; não importados em grafo vivo, nenhum treinamento, nenhum acesso a pessoas, biometria, câmera, contas, sistemas reais ou operação externa. Nenhum código, figura ou corpus de terceiros reproduzido. Hipóteses e testes não comprovados.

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
