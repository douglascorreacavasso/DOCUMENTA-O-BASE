# 10 - ORIGAMI — motor de dobra e camadas

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao documento Word numerado existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/ORIGAMI) · [Commit observado](https://github.com/douglascorreacavasso/ORIGAMI/commit/e7e02417f8552645af829b6f3dd3dfbc41d3fd83).

O motor de dobradura recebeu correções para manter ordem física das camadas durante viradas, separar sobreposições em microfaces sem esticar o papel, indexar costuras por varredura de intervalos e detectar cruzamentos rasos entre placas quase paralelas. O commit 335f331f80d2 em js/dobra_motor.js separa tolerância geométrica de espessura (epsGeom limitado a 1e-9) e exige cruzamento interior nos dois planos, evitando classificar simples contato de borda como atravessamento. O último commit sincroniza a versão embutida no index com o motor fonte.

**Fluxo:** passo de dobradura → geometria rígida e vincos → ordenação de camadas → detecção e separação de contatos → renderização → próximo quadro. Modo aula, catálogo de máscaras e simulador devem permanecer independentes da correção.

**Aceitação:** inspecionar movimento intermediário, não só início/fim; barco 20/21, folhas quase paralelas, virada de câmera, arestas em contato, máscaras aprovadas. Verificar distância entre pontos na folha, ausência de interpenetração e paridade do index com js/dobra_motor.js. A presença dos commits não garante ausência de colisões em todas as dobras.

**Telas:** [comparativo histórico do barco](https://github.com/douglascorreacavasso/ORIGAMI/blob/main/feedback/barco21_maos/RELATORIO_BARCO_21_PASSOS_MOTOR_X_MAOS.html); capturas atuais do motor não verificadas.

**Estado da evidência:** leitura de fontes e histórico do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
