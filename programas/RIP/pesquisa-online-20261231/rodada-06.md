# RIP — Rodada 06: História, preservação e taxonomia dos jogos

Use o catálogo e recibos de versões próprias como padrões de preservação, não os jogos originais. Um inventário de código não prova execução; replay/manifesto e ambiente são registros separados.

Critérios planejados, não resultados de testes. A URL comum a mais de um projeto conta uma vez.

## 06-RESTORE — [PDP-1 Restoration Project](https://www.computerhistory.org/pdp-1/restoration/)
- **Origem:** Computer History Museum; relatório de equipe de restauração. **Acesso:** página oficial consultada. **Direitos:** © Computer History Museum; somente síntese.
- **Observação documentada:** A equipe documenta restauração reversível, testes graduais de máquina/periféricos e execução preservada de um jogo de 1962 em 2005.
- **Aplicação proposta:** Registrar ambiente, versão e intervenções em cada referência histórica; separar prova de execução de mera catalogação de arquivo.
- **Critério independente a executar:** Dois ambientes fictícios com versão distinta: recibos devem mostrar contexto e versão, não afirmar paridade sem observação; rollback restaura SHA.
- **ID:** `source:89b0da9aa622c399754e4a50` · conceito `concept:r06:restore`.

## 06-CAPTURE — [Video Game Play Capture Project](https://www.museumofplay.org/collections/icheg/video-game-play-capture-project/)
- **Origem:** The Strong / ICHEG; metodologia institucional. **Acesso:** página oficial consultada. **Direitos:** direitos do museu/obras; não baixar vídeos ou screenshots.
- **Observação documentada:** A captura em operação foi desenvolvida com sistemas originais; vídeo preserva comportamento temporal que uma foto estática não mostra; serviços encerrados podem impedir continuidade.
- **Aplicação proposta:** Acrescentar ao Atlas R23 dimensão temporal e estado de observação: captura, documentação, ou jogabilidade comprovada, sem reutilizar mídia.
- **Critério independente a executar:** Para 12 fichas sintéticas com início, mudança de estado e término, um screenshot não pode qualificar como evidência de transição; campos não observados = desconhecido.
- **ID:** `source:4b6c8765c4d4736e147de48e` · conceito `concept:r06:capture`.

## 06-LOC — [Recommended Formats Statement: Software and Video Games](https://www.loc.gov/preservation/resources/rfs/software-videogames.html)
- **Origem:** Library of Congress; diretriz de preservação. **Acesso:** página oficial consultada. **Direitos:** texto institucional dos EUA; anexos e obras têm direitos próprios; sem redistribuição.
- **Observação documentada:** Recomenda preservar fonte, build final, distribuição, plataforma e documentação com metadados de compilação, direitos, versões e alternativas quando dependências externas impedem uso.
- **Aplicação proposta:** Usar checklist de recibo para versões próprias do PLAYER/RIP: fonte pinada, configuração, manifesto, build se aprovado, dependências, evidência e licença.
- **Critério independente a executar:** Manifesto sintético com 8 campos obrigatórios e dois deliberadamente ausentes: validação rejeita ambos; um build sem plataforma verificável recebe status parcial.
- **ID:** `source:6698ce13ea2344ce6b971c0c` · conceito `concept:r06:loc`.

## 06-ONTOLOGY — [Towards an Ontological Language for Game Analysis](https://dl.digra.org/index.php/dl/article/view/136)
- **Origem:** Zagal, Mateas, Fernández-Vara, Hochhalter, Lichti; DiGRA 2005. **Acesso:** resumo primário consultado. **Direitos:** licença por PDF não aferida; resumo primário.
- **Observação documentada:** Descreve ontologia evolutiva de conceitos abstraídos de jogos, com categorias superiores relativas a interface, regras, objetivos e entidades/manipulação.
- **Aplicação proposta:** Propor grafo de capacidades no PLAYER, com herança revisável, evidência e relações entre ação, recurso, condição e resultado, em contraste com árvore rígida de títulos.
- **Critério independente a executar:** Schema com 5 famílias, duas relações many-to-many e contraexemplos: nova variante não duplica conceitos nem sobrescreve classificação anterior.
- **ID:** `source:d064f80de3c892c823436763` · conceito `concept:r06:ontology`.
