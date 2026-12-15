# 02 — Backrooms_experimento — controles e continuidade
**15/12/2026 | Autor do projeto: Douglas Corrêa Cavasso.**

## Problemas identificados no código
O HTML único `backrooms_3d_v2.html` continha controle por teclado e toque sem limpeza em perda de foco, repetição de P/U/R por evento de teclado, movimento diagonal acima da velocidade nominal e ausência de cancelamento do toque de câmera. O botão de entrada não bloqueava uma segunda inicialização do loop.

## Alterações publicadas
- Limpeza de teclas e joystick ao perder foco, ocultar aba e sair do pointer lock.
- Comandos de nível ignorados antes da entrada e em repetição automática; limites 1–100 preservados.
- WASD e setas equivalentes sem duplicação de velocidade, vetor limitado à magnitude 1, entrada analógica preservada.
- Cancelamento de toque da câmera e proteção contra nova inicialização.
- R continua regenerando inclusive o nível 1.
- Geometria procedural e estética originais preservadas; não foi feita homologação de colisão ou de todas as salas.

[Alteração](https://github.com/douglascorreacavasso/Backrooms_experimento/commit/240b486d28598ac837e817860d6132450e8871fb) · [Regeneração](https://github.com/douglascorreacavasso/Backrooms_experimento/commit/de7d7150c6505e86e9ac87fc90991228971e0b15) · [CI aprovada](https://github.com/douglascorreacavasso/Backrooms_experimento/actions/runs/49461979208).

**Testes:** node --test tests/controls.test.cjs — 4 aprovados, 0 falhas. Validação de sintaxe do script completo e execução de controles em contexto simulado Node. Sem execução WebGL, teste de toque físico ou novos prints. Three.js ainda depende do CDN. Próxima bateria: colisões de canto, conectividade procedural e teste em navegador/celular.


## Segunda bateria — colisão com paredes reais
O teste anterior usava arredondamento de célula com deslocamento de meia célula em relação às paredes renderizadas; ignorava rotação, escala e deslocamento procedural. O motor agora registra retângulos orientados das paredes, testa círculo do jogador contra a geometria e subdivide o movimento, mantendo deslizamento ao longo da parede. Limites externos preservados. Dois testes adicionais de cantos, parede rotacionada, limite, túnel e deslizamento foram incorporados à bateria. [Commit](https://github.com/douglascorreacavasso/Backrooms_experimento/commit/0549ea4408606707afc7856bd89db0944cb311ba) · [CI aprovada](https://github.com/douglascorreacavasso/Backrooms_experimento/actions/runs/49470009181). Não cobre móveis, NPCs, spawn em níveis profundamente distorcidos ou execução WebGL; conectividade e validação visual continuam pendentes.
