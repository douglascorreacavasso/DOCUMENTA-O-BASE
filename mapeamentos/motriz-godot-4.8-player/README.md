# Godot 4.8 → MOTRIZ / PLAYER: mapa de referência

Levantamento técnico de APIs e arquivos da tag oficial [4.8-stable](https://github.com/godotengine/godot/tree/4.8-stable), fixada no commit `6b1d9928daae3867beddb1110a99468b4b09cf34`. O [catálogo JSON](mapeamento-godot-player.json) fixa um blob Git por caminho para revalidação. Não foram importados código-fonte, scripts, assets, modelos ou binários do Godot para MOTRIZ/PLAYER. Nenhum peso foi treinado e nenhum componente do PLAYER foi substituído.

| Área | Estado observado | Como é útil ao PLAYER |
|---|---|---|
| Árvore de cenas | Fragmento testado | Empacotar e reabrir uma hierarquia preservando o vínculo de propriedade dos nós. |
| Renderização | Catalogada | Referência de arquitetura para capacidades e fallback; não portar renderer ou prometer ganho de FPS. |
| Recursos e materiais | Fragmento testado | Persistir propriedade metal/rough de forma verificável antes de comparar PBR do PLAYER. |
| UI de runtime | Fragmento testado | Separar layout lógico e desenho; preparar testes independentes de foco, toque e acessibilidade. |
| Extensões do editor | Catalogadas | Separar plugins do editor e runtime; não portar EditorNode ou executar plugins descobertos. |
| Animação | Fragmento testado | Compartilhar contrato de clipe, nome e duração; não valida blend, esqueleto ou retarget. |
| Colisão no jogo fictício | Fragmento testado | Testar inclusão/exclusão por camada numa caixa estática de jogo; não valida física real nem contato contínuo. |
| Assets | Fragmento testado | Ponte GLB de ida e volta antes de conectar exportação de projeto; editor e templates não testados. |
| Áudio de jogo | Fragmento testado | Organizar buses e streams; sem som tocado, codecs ou latência medidos. |

## Evidência e limites

[Log real](smoke.log): 10/10 verificações via Godot `4.8.stable.official.6b1d9928d` no Linux headless, usando fixture própria geométrica (um bloco da cena). A bateria testou versão, hierarquia, persistência de material, GLB, mínimo de layout, biblioteca de clipe, máscara de colisão positiva/negativa e configuração de bus/stream. O modo headless não homologou render gráfico, áudio audível, performance, editor, exportação de jogo ou Windows. O SHA-256 do executável provisionado nessa máquina está no JSON como inventário da execução; não é hash do ZIP oficial nem substitui validação de procedência do instalador Windows.

As APIs podem orientar **adaptadores**; os arquivos C++ referenciados dependem do runtime Godot e não são motores autônomos. Para integrar ao MOTRIZ, importar neste momento apenas o índice como **referência não executável**, sem marcar como treino ou componente pronto. A integração com PLAYER começa por um ativo GLB criado no projeto, compara material, transforms, eixos e reimportação com o pipeline nativo e mantém o importador anterior como fallback. Só considerar escrita automática no PLAYER depois de regressão autorizada.

## Licenças

O [LICENSE.txt upstream fixado](https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/LICENSE.txt) é MIT para código próprio e exige preservar copyright e licença quando houver redistribuição de cópia ou porção substancial. O [COPYRIGHT.txt fixado](https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/COPYRIGHT.txt) documenta dependências de terceiros. Inventariar dependências do build e licenças dos assets isoladamente antes de qualquer redistribuição. Este pacote é somente documentação, metadados e saída reduzida de teste; não embute partes do Godot.
