# PLAYER — Rodada 07: Design sistêmico, arquitetura de jogos, eventos e NPC virtual

A arquitetura deve manter a lista de mesas do PLAYER e o editor original. Não criar outro estúdio. Proposta de ordem: IDs de cena/instância → picking e escopos → funções e folhas → behaviors/sinais → debugger → simulação NPC. As funcionalidades de GDevelop/Godot são referências de comportamento, não autorização para copiar código. O núcleo didático de navegação AABB/BFS existente no RIP/PLAYER serve como hipótese de reaproveitamento, não como prova de integração atual.

Critérios planejados, não resultados de testes. A URL comum a mais de um projeto conta uma vez.

## 07-MDA — [MDA: A Formal Approach to Game Design and Game Research](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/)
- **Origem:** Hunicke, LeBlanc, Zubek; AAAI 2004. **Acesso:** resumo primário consultado. **Direitos:** artigo; direitos/relicença não verificados; resumo primário.
- **Observação documentada:** Distingue mecanismos implementados, dinâmica produzida pela interação e experiência pretendida; oferece lente de revisão entre desenvolvimento e pesquisa.
- **Aplicação proposta:** Planejamento de cada jogo: regras observáveis, efeitos em execução e experiência desejada atribuídos separadamente; experiência não é garantida por teste de função.
- **Critério independente a executar:** Comparar duas variantes de economia em simulação fixa; testar invariantes mecânicos antes de avaliação humana da experiência. Resultado estético permanece hipótese até teste.
- **ID:** `source:b16c19af17c22cc208200a80` · conceito `concept:r07:mda`.

## 07-PICKING — [Object Picking](https://wiki.gdevelop.io/gdevelop5/events/object-picking/)
- **Origem:** GDevelop; documentação oficial. **Acesso:** página oficial consultada. **Direitos:** licença documental não aferida; nenhum código/interface reproduzido.
- **Observação documentada:** Filtragem de instâncias é contextual ao evento e descendentes, restaura seleção do pai; criação e seleção global alteram o conjunto afetado.
- **Aplicação proposta:** Mesa de eventos nativa: manter pilha de conjuntos selecionados por evento, ID de instância estável e operadores explícitos de filtragem/reseleção.
- **Critério independente a executar:** Fixture 6 instâncias/2 tipos/3 níveis de evento; ação de filho altera somente 2 esperadas, depois pai volta a 4; irmão não herda subconjunto do filho.
- **ID:** `source:a6af52e18889959db6dc1ad9` · conceito `concept:r07:picking`.

## 07-EACH — [For each object event](https://wiki.gdevelop.io/gdevelop5/events/foreach/)
- **Origem:** GDevelop; documentação oficial. **Acesso:** página oficial consultada. **Direitos:** consulta e síntese; licença não aferida.
- **Observação documentada:** Iteração pode processar instâncias individualmente, ordenar e limitar; comportamento 'uma vez' não implica automaticamente estado individual.
- **Aplicação proposta:** Representar laço como nó tipado, com ordenação estável, limite e estado por instância; evitar trabalho duplicado quando ações já operam sobre coleção.
- **Critério independente a executar:** Cenário de 10 recursos: ordenar por distância e desempatar por ID, consumir somente 3; contagem final e soma independentes, nenhuma cobrança duplicada em três ticks.
- **ID:** `source:bdd9029cba5c9a18563ce70f` · conceito `concept:r07:each`.

## 07-VARS — [Variables](https://wiki.gdevelop.io/gdevelop5/all-features/variables/)
- **Origem:** GDevelop; documentação oficial. **Acesso:** página oficial consultada. **Direitos:** consulta e síntese; licença não aferida.
- **Observação documentada:** Escopos variam em acesso e vida útil, incluindo global, cena, evento e objeto. Nome em colisão possui regra de resolução documentada.
- **Aplicação proposta:** Criar símbolo tipado com identificador de escopo; resolver colisão explicitamente e alertar shadowing; exportar/importar valores sem misturar cenas.
- **Critério independente a executar:** O mesmo nome em 4 escopos retorna o binding declarado; instância A não altera B; recriar cena reseta somente estado de cena; erro de tipo não muda estado.
- **ID:** `source:71a34980f331210dec40f21e` · conceito `concept:r07:vars`.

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

## 07-BEHAVIOR — [Custom behaviors](https://wiki.gdevelop.io/gdevelop5/behaviors/events-based-behaviors/)
- **Origem:** GDevelop; documentação oficial. **Acesso:** página oficial consultada. **Direitos:** consulta e síntese; licença não aferida.
- **Observação documentada:** Comportamentos são unidades reutilizáveis ligadas ao objeto, com propriedades e pontos de atualização pré/pós-evento.
- **Aplicação proposta:** Motor de behaviors com ciclo de vida documentado, propriedades por instância, prioridades e integridade do grafo; não hardcode gêneros.
- **Critério independente a executar:** Duas entidades com mesmo comportamento e parâmetros distintos mantêm estados independentes; fixture grava ordem antes→evento→depois; remoção do objeto cancela agenda.
- **ID:** `source:0c666e400bd0601b977f3d5b` · conceito `concept:r07:behavior`.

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

## 07-NPC — [NavigationAgent3D](https://docs.godotengine.org/en/stable/classes/class_navigationagent3d.html)
- **Origem:** Godot Engine; referência API stable. **Acesso:** página oficial consultada. **Direitos:** documentação CC BY 3.0; autores/comunidade Godot; FAQ oficial.
- **Observação documentada:** Atualização de percurso e avanço do agente têm ciclo explícito; navegação e desvio local são responsabilidades diferentes. Reentrância em callbacks pode causar repetição indevida.
- **Aplicação proposta:** Somente NPC virtual: distinguir objetivo, caminho, movimento e bloqueio. Usar pathfinding já existente do PLAYER onde suficiente; integrar replanejamento com estados e oráculos.
- **Critério independente a executar:** Mapas de jogo gerados, 128 casos com oráculo BFS para grade uniforme. Em mapa dinâmico, caminho inválido retorna estado bloqueado/replanejar e não teletransporta; comparar custo/tempo.
- **ID:** `source:deef93b266f91209f12c4813` · conceito `concept:r07:npc`.
