# RIP — Rodada 07: Design sistêmico, arquitetura de jogos, eventos e NPC virtual

Reutilizar como critérios de comparação para a investigação de melhorias do PLAYER. A mesa de melhoria deve formular contrato, teste e recibo, não declarar clone funcional por ter inventariado fontes. Não executar software de terceiros nem produzir assets.

Critérios planejados, não resultados de testes. A URL comum a mais de um projeto conta uma vez.

## 07-MDA — [MDA: A Formal Approach to Game Design and Game Research](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/)
- **Origem:** Hunicke, LeBlanc, Zubek; AAAI 2004. **Acesso:** resumo primário consultado. **Direitos:** artigo; direitos/relicença não verificados; resumo primário.
- **Observação documentada:** Distingue mecanismos implementados, dinâmica produzida pela interação e experiência pretendida; oferece lente de revisão entre desenvolvimento e pesquisa.
- **Aplicação proposta:** Planejamento de cada jogo: regras observáveis, efeitos em execução e experiência desejada atribuídos separadamente; experiência não é garantida por teste de função.
- **Critério independente a executar:** Comparar duas variantes de economia em simulação fixa; testar invariantes mecânicos antes de avaliação humana da experiência. Resultado estético permanece hipótese até teste.
- **ID:** `source:b16c19af17c22cc208200a80` · conceito `concept:r07:mda`.

## 07-EXTERNAL — [External Events](https://wiki.gdevelop.io/gdevelop5/interface/events-editor/external-events/)
- **Origem:** GDevelop; documentação oficial. **Acesso:** página oficial consultada. **Direitos:** consulta e síntese; licença não aferida.
- **Observação documentada:** Folha externa encapsula blocos grandes e sua seleção de objetos depende da cena associada; pode ser referenciada em vários contextos.
- **Aplicação proposta:** Mesa de folhas reutilizáveis com dependências, versão, contrato de cena e imports explícitos; distinguir biblioteca e instância de folha.
- **Critério independente a executar:** Uma folha com dois imports em cenas distintas: detecta nome de objeto inexistente e ciclo; edição da biblioteca invalida cache sem duplicar IDs.
- **ID:** `source:fc24d3d6d219128f407f1bc7` · conceito `concept:r07:external`.

## 07-FUNC — [Functions — custom actions, conditions and expressions](https://wiki.gdevelop.io/gdevelop5/events/functions/)
- **Origem:** GDevelop; documentação oficial. **Acesso:** página oficial consultada. **Direitos:** consulta e síntese; licença não aferida.
- **Observação documentada:** Funções permitem unidades paramétricas reutilizáveis; folhas externas e funções têm restrições de acoplamento distintas.
- **Aplicação proposta:** Adicionar assinatura tipada para ação/condição/expressão, tipos de objeto, contrato de retorno; separar comportamento com estado de função pura.
- **Critério independente a executar:** Cinco argumentos válidos e cinco inválidos; expressão pura produz resultado esperado e não grava, não recursa sem orçamento; incompatibilidade de tipo bloqueia chamada.
- **ID:** `source:a42a281bbf86c5459300a9d5` · conceito `concept:r07:func`.

## 07-DEBUG — [Game Debugger and Profiler](https://wiki.gdevelop.io/gdevelop5/interface/debugger/)
- **Origem:** GDevelop; documentação oficial. **Acesso:** página oficial consultada. **Direitos:** direitos da documentação; uso consultivo; produto pode ter funcionalidades condicionadas.
- **Observação documentada:** Painel inspeciona instâncias, propriedades e variáveis em execução; pausa/atualização e custos de eventos/render ajudam a localizar falhas.
- **Aplicação proposta:** Conectar debugger do PLAYER à VM de eventos, amostragem de tempo, IDs, trilha de mudanças e edição somente em preview explicitamente autorizada.
- **Critério independente a executar:** Em fixture 1000 ticks, alinhar eventos por tick, pausas congelam relógio lógico, logs com IDs não se confundem; inspecionar não grava projeto.
- **ID:** `source:183616b649c055c61988ae1c` · conceito `concept:r07:debug`.

## 07-NODES — [Nodes and Scenes](https://docs.godotengine.org/en/stable/getting_started/step_by_step/nodes_and_scenes.html)
- **Origem:** Godot Engine; documentação stable. **Acesso:** página oficial consultada. **Direitos:** documentação CC BY 3.0; Juan Linietsky, Ariel Manzur e comunidade Godot; https://docs.godotengine.org/en/stable/about/faq.html.
- **Observação documentada:** Cenas agrupam árvores de nós e tornam conjuntos reutilizáveis como tipos em outras cenas; uma cena raiz é ponto de entrada.
- **Aplicação proposta:** Estrutura de cenas prefabricadas com referências de instância e overrides separados; componentes independentes para aparência, colisão, estado e input.
- **Critério independente a executar:** Instanciar prefab 10 vezes; modificar override de uma sem alterar as outras; rejeitar ciclo de parentesco; serialização ida/volta conserva IDs.
- **ID:** `source:02f58c100063244568a5ed83` · conceito `concept:r07:nodes`.

## 07-SIGNALS — [Using signals](https://docs.godotengine.org/en/stable/getting_started/step_by_step/signals.html)
- **Origem:** Godot Engine; documentação stable. **Acesso:** página oficial consultada. **Direitos:** documentação CC BY 3.0; autores/comunidade Godot; FAQ oficial.
- **Observação documentada:** Sinais permitem reagir a eventos de outro componente sem dependência rígida; posição temporal e ciclo de vida da conexão são importantes.
- **Aplicação proposta:** Bus tipado de eventos locais, conexão/desconexão automática do dono e rastreio de origem no editor, sem chamar scripts arbitrários.
- **Critério independente a executar:** Duas conexões autorizadas recebem uma emissão; vínculo removido não recebe; listener que falha fica registrado sem impedir listener independente; ciclo de evento detectado.
- **ID:** `source:d433d660304a3f1676414128` · conceito `concept:r07:signals`.
