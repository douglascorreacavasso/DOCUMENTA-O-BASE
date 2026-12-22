# Godot 4.8 → MOTRIZ / PLAYER: catálogo por operação

Esta rodada vai além do mapa anterior de subsistemas. Para cada operação registramos entradas/tipos, saídas, guarda, passos, dependências/interações de uso, fonte oficial com caminho/linha/blob Git e nível de evidência. O catálogo registra contratos e padrões para o PLAYER, não traz módulos C++ portados, ferramentas autônomas instaladas, dados privados ou pesos treinados.

## Verificado no Godot Windows

- Godot 4.8.stable.official, revisão **6b1d9928daae3867beddb1110a99468b4b09cf34**. O EXE local usado foi conferido com SHA-256 **8c7728414c31641c0ce9411dc0e00f2f06915890d7fbf94e63b6592379ee491c** antes de cada lote. Janela do editor nunca foi aberta; cenário sintético novo.
- 23/23 verificações no lote A e 40/40 no B: **62 operações de API** mais uma verificação de identidade do runtime. O lote A cobre hierarquia, grupo, ownership, serialização, reparent, base e inversa afim, snap e geometria. O lote B cobre superfície/indexação/UV/AABB, textura e parâmetros de materiais, persistência e GLB, câmera e luz, animação, layout, colisões estáticas virtuais, mapa de tiles e áudio.
- **20 operações de GUI** foram localizadas em código do editor: Scene Dock, gizmos, snap, alinhamento à vista, câmera, Inspector, UV2 de lightmap, importadores, keyframes, timeline, TileMap, buses e export presets. Elas permanecem *fonte-analisada / não executado*. A verificação da API subjacente não homologa cliques, UndoRedo de editor, touch, render, GPU ou template de exportação de jogo.
- **82 guardas, 82 receitas por operação e 23 fórmulas declaradas**. Fórmulas só representam as relações explicitadas pela fonte e pela prova, dentro do escopo do registro. Passar em um caso não verifica todos os formatos ou cenários possíveis.

### Correção que a execução revelou

A primeira hipótese considerava que triângulo plano teria AABB com espessura Z rigorosamente zero. O Godot retornou **(2, 3, 0,00001)** para a fixture. O código do RenderingServer nesse commit limita o mínimo de tamanho por eixo, então o teste foi corrigido com esse contrato e reexecutado. Para o PLAYER, geometria plana e largura da caixa de render são fatos diferentes. O piso observado não é tolerância universal para qualquer backend ou malha.

## Arquivos e reprodução

- **contratos-fontes.json** — catálogo rico e verificável; um item por operação. Inclui referências exactas de arquivo/linha/blob e passos reproduzíveis.
- **prova_a.gd / prova_b.gd** — GDScript original, sem dependência de assets externos.
- **recibo-a.json / recibo-b.json**, logs dos dois lotes e diagnóstico AABB — provas separadas por operação/resultado. `gerar_catalogo.py` valida e gera envelopes MOTRIZ e índices de recibos ligados ao SHA dos scripts, logs e EXE.
- **resumo.json** — SHA dos envelopes e recibos, totais e revisão.
- Não é necessário ter base ou licença de terceiros para abrir o catálogo; para repetir o teste, use o binário oficial verificado dessa revisão. Não passe projetos ou scripts de desconhecidos.

No PowerShell, nesta pasta:

    & .\rodar-provas.ps1 -Godot 'C:\caminho\Godot_v4.8-stable_win64.exe'
    py -3.14 -B gerar_catalogo.py

A ação cria apenas arquivos de fixture locais (dois logs, recibos, GLB/TSCN temporários) nesta pasta. Não instala plugins, não acessa rede, não executa código baixado durante a prova e não usa controladores físicos. O teste de áudio verifica parâmetros, roteamento e duração lógica, nunca reproduz ou mede sinal sonoro. Headless não certifica renderização gráfica, luz, sombra, qualidade PBR, FPS ou UI do editor.

## Aplicações prioritárias no PLAYER

1. **Árvore/transformações:** separar world/local, reproduzir reparent com e sem preservação e associar ownership antes de exportar. Validar campos e desfazer antes de acoplar ao editor.
2. **Pipeline GLB:** testar reimportação de mesh indexada com UV e material conhecido; auditar nós, eixos, dependências de textura e limites do recurso. A prova mantém formato GLB; não qualifica outros exportadores.
3. **Animação e mapas:** estabelecer contratos de tempo em segundos, interpolação explícita e células por fonte/atlas/alternativa. Adicionar teste de mudanças de máscaras e caixas que só tangenciam.
4. **Inspector e UI:** da fonte do Editor, registrar receita manual antes de implementar equivalência no PLAYER. Não contar ferramentas não executadas como motores portados.

## Licença e escopo

O [LICENSE.txt fixado](https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/LICENSE.txt) cobre o código próprio do Godot sob MIT. Consultar também [COPYRIGHT.txt](https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/COPYRIGHT.txt) para bibliotecas, fontes e dependências; não supor que os assets são MIT. Não foi redistribuído fonte upstream nem executável. O barramento diferencia registro de contrato, teste real e treinamento. O aprendizado desta rodada é evidência e conhecimento reutilizável, não ajuste de pesos.
