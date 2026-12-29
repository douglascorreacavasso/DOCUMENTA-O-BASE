# PLAYER — fichas técnicas R23 | parte 1

As medidas e quantidades são propostas de protótipo, não aferições do original. Os links referem páginas de consulta externas; não são licença nem recomendação de download. Não há imagens incorporadas.

### CW3-R8-01 | Creeper World 3: Arc Eternal — M01 | Bacias e canais entre platôs

- [Página de referência](https://store.steampowered.com/app/280220/Creeper_World_3_Arc_Eternal/)
- Prévia medida: 512 × 512 px.
- Ambiente: Visão superior: grande área violeta inundada, depressões escuras, terreno em camadas e rede de pontos sobre a superfície; HUD superior de recursos e inferior de construção.
- Dimensões propostas: 128×96 células; célula 1,25 m virtual; mapa 160×120 m; alturas propostas 0–7 em intervalos de 0,6 m; canal 4–8 células; margem de 2 células.
- Objetos propostos: 1 base de 4×4 células; 3 emissores de fluido de 2×2; 16 conectores de 1×1; 6 defensores de 1×1; 4 depressões e 2 passagens estreitas.
- Materiais (9 famílias propostas, não texturas reais): Terreno baixo rocha escura; terraços pedra cinza com contorno; planície musgo; borda do canal terra úmida; fluido adversário violeta translúcido; fluido aliado ciano translúcido; conector metálico verde; estrutura defensiva metal fosco; HUD grafite.
- Fase: Destravar base, ligar conectores até bordas, conter propagação por dispositivos virtuais, reparar rede desligada, eliminar emissores e drenar resíduo.
- Regras: Energia percorre conexões alcançáveis; fluido segue alturas; uma célula de canal recebe líquido somente pela fronteira vizinha; dispositivos consomem fluido por evento de jogo; estados separados.
- Teste: Fluxo não cria massa; desconectar uma ponte desativa somente ramificação sem energia; resíduos caem a zero conforme regra, sem atravessar void.

### CW3-R8-02 | Creeper World 3: Arc Eternal — M02 | Fortificação quadrada e malha de energia

- [Página de referência](https://www.indiedb.com/games/creeper-world-3-arc-eternal/images/creeper-world-3-screenshots7)
- Prévia medida: 384 × 384 px.
- Ambiente: Platô verde retangular, base azul brilhante dupla, linhas brancas entre nós, muralha escura, elementos pontuais magenta e fluido azul ao norte.
- Dimensões propostas: 96×80 células; célula de 1,5 m; fortificação 32×24 células; muralha virtual 1 célula de espessura, altura 5 níveis; faixa de segurança 3 células.
- Objetos propostos: 2 núcleos de energia 3×3; 24 conectores em malha de 3–5 células; 12 defensores de 2×2; 16 produtores de recurso abstrato; 1 perímetro com 3 entradas.
- Materiais (10 famílias propostas, não texturas reais): Planalto grama; muralha ardósia; piso interno terra compacta; pedras dispersas granito; azul fluido; tronco da base metal azul; cristais magenta; conectores esferas verdes; linhas de rede brancas; HUD cinza.
- Fase: Formar rede inicial, ligar segunda base, defender limite, expandir produção e testar desconexões.
- Regras: Rede tem topologia e capacidade; cada nó constrói após energia suficiente e pode perder alimentação; terreno alto reduz fluxo por altitude, sem invulnerabilidade arbitrária.
- Teste: Medir demanda/energia, remoção de nó, redundância de alimentação e contorno de fluido.

### CW3-R8-03 | Creeper World 3: Arc Eternal — M03 | Ilhas escalonadas e núcleos em cristas

- [Página de referência](https://steamcommunity.com/app/280220?l=russian)
- Prévia medida: 384 × 384 px.
- Ambiente: Mosaico de ilhas verdes de formas irregulares em níveis, água azul nas regiões baixas, círculos de estruturas e linhas de energia distribuídas.
- Dimensões propostas: 144×104 células; célula 1,25 m; 6 ilhas de 12–32 células de largura; 4 níveis por ilha; desnível 0,8 m/nível; passagens de 3–6 células.
- Objetos propostos: 1 base inicial 4×4; 5 postos de controle de 3×3; 28 conectores; 4 emissores; 8 defensores; 6 regiões.
- Materiais (10 famílias propostas, não texturas reais): Relva baixa; relva alta; solo arenoso das bordas; terraço pedra musgo; água ambiente azul; líquido adversário roxo; núcleo anel branco/azul; linhas de conexão ciano; sombra de relevo; painel escuro.
- Fase: Conquistar ilha inicial, ampliar rede entre ilhas válidas, estabilizar fluxo, resolver objetivo de cada região.
- Regras: Célula vazia não aceita fluido; ponte tem tipo atravessável; alcance da conexão limitado por distância de jogo e conectividade. Não misturar água decorativa com fluido volumétrico de combate.
- Teste: Testar conectividade de ilhas, selagem de void e avanço regional.

### CW3-R8-04 | Creeper World 3: Arc Eternal — M04 | Planície inundada com caminhos segmentados

- [Página de referência](https://www.fanatical.com/en/game/creeper-word-3-arc-eternal)
- Prévia medida: 512 × 512 px.
- Ambiente: Grande massa roxa semiopaca, traçado ortogonal escuro, pequenos nós circulares e fronteira verde reduzida à esquerda.
- Dimensões propostas: 112×96 células; célula 1,25 m; grade de canais 6–10 células; elevação 0–4 níveis de 0,6 m; nós separados 5 células; plataformas de 8×8.
- Objetos propostos: 1 base 3×3; 10 junções; 8 santuários abstratos de 2×2; 8 defensores; 2 emissores; 6 segmentos de drenagem.
- Materiais (9 famílias propostas, não texturas reais): Piso arenoso baixo; faixa de pedra escura; terraço rocha cinza; fluido violeta; fluido aliado azul-esverdeado; marcador azul; estrutura amarela; ícone inimigo vermelho; HUD cinza.
- Fase: Recuperar espaço inundado, construir rede em rotas liberadas, avançar de segmento em segmento, neutralizar fontes fictícias.
- Regras: Canais têm custo de passagem e altitude; fluxo é cálculo em célula, não representação só visual. Capturar segmento exige condição explícita de massa.
- Teste: Testar propagação em curvas, fluxo residual, construção em célula inundada e recuperação.

### CW3-R8-05 | Creeper World 3: Arc Eternal — M05 | Pontes estreitas sobre abismo e bases reticuladas

- [Página de referência](https://gameverse.com.ua/game/creeper-world-3-arc-eternal/)
- Prévia medida: 512 × 512 px.
- Ambiente: Mundo espacial escuro, corredor roxo horizontal estreito, duas regiões de terreno conectadas por redes; fundo estrelado fora da área jogável.
- Dimensões propostas: 128×96 células, 1,5 m por célula; ponte 4–5 células de largura, comprimento 40; 3 plataformas 24×18; desnível 0–6 níveis.
- Objetos propostos: 1 base, 2 postos, 18 conectores, 4 dispositivos defensivos em cada extremidade, 3 fontes, 2 pontes.
- Materiais (9 famílias propostas, não texturas reais): Abismo fundo espacial; ponte laje roxa; face vertical estratificada; platô verde; fluido azul-violeta; conexão branca; nó verde; dispositivo metal laranja; HUD escuro.
- Fase: Criar núcleo e ramificações, liberar a ponte, assegurar extensão, recuperar segunda plataforma.
- Regras: Abismo nunca aceita colocação de estruturas nem massa; ponte possui células navegáveis, capacidade e limite de fluxo. Estado da rede é distinto da topografia.
- Teste: Testar borda de abismo, roteamento, grafo desligado e simulação de transporte.

### CW3-R8-06 | Creeper World 3: Arc Eternal — M06 | Deserto com perímetro quadrado

- [Página de referência](https://www.instant-gaming.com/en/8940-buy-creeper-world-3-arc-eternal-pc-mac-game-steam/)
- Prévia medida: 384 × 384 px.
- Ambiente: Planície areia ocre, manchas circulares violetas, quadrado de base com linhas diagonais, nós e objetos no interior.
- Dimensões propostas: 96×96 células; 1,5 m virtual; base quadrada 28×28 células; 4 bacias circulares de diâmetro 8–14 células; 2 níveis baixos e 4 altos.
- Objetos propostos: 1 base de 4×4, 4 vértices reforçados, 16 nós, 12 módulos defensivos, 4 emissores circulares, 1 estoque abstrato de energia.
- Materiais (9 famílias propostas, não texturas reais): Areia ocre; terra compactada; contorno muro cinza; pedra espalhada; fluido roxo; luz do núcleo ciano; conexões verde/branco; módulo cobre; textura de grade HUD.
- Fase: Construir malha quadrada, segurar manchas, completar objetivos externos sem romper fornecimento.
- Regras: Distribuição depende de conexão e distância lógica; círculo de fluido tem massa, não raio de dano fixo; cada dispositivo tem raio abstrato de interação e custo.
- Teste: Testar limite do perímetro, expansão radial, estabilidade energética e vitória.

### CW3-R8-07 | Creeper World 3: Arc Eternal — M07 | Labirinto topográfico com depressão central

- [Página de referência](https://www.igromania.ru/game/16437/Creeper_World_3_Arc_Eternal.html)
- Prévia medida: 512 × 512 px.
- Ambiente: Terraços violetas radiais, trilhas pretas separadoras, área central quadrada com fonte circular vermelha; formas geométricas concêntricas.
- Dimensões propostas: 120×120 células; célula 1,25 m; 6 octantes/bacias em degraus; cada elevação de 0,7 m; ilha central 14×14; canais 2–4 células.
- Objetos propostos: 1 fonte principal 3×3; 6 bacias secundárias; 1 base externa 4×4; 18 conectores; 10 módulos de controle; 6 passagens.
- Materiais (9 famílias propostas, não texturas reais): Relevo estratificado cinza; fundo rebaixado preto; fluido violeta; terraço lilás; fonte circular vermelho/âmbar; conector verde; módulo defensivo metal; iconografia de alvo abstrato; HUD grafite.
- Fase: Partir de borda, conquistar bacias sequenciais, controlar fonte central, drenar massa restante.
- Regras: Perfil de cenário define se fontes secundárias precisam ser eliminadas; fluxo segue desnível e não atravesse barreira de void; conclusão exige fontes desativadas e massa abaixo do limiar.
- Teste: Testar eventos de fonte, escoamento em camadas, região isolada e condição final.

### CW3-R8-08 | Creeper World 3: Arc Eternal — M08 | Rede cruzada em abismo

- [Página de referência](https://games-stats.com/steam/game/creeper-world-3-arc-eternal/)
- Prévia medida: 384 × 384 px.
- Ambiente: Grandes áreas sem terreno, estruturas em lados opostos, pequenos pontos circulares e linhas diagonais/rede cruzada no centro.
- Dimensões propostas: 144×112 células, 1,25 m; dois platôs 36×28, ligação entre quatro corredores de 4 células; janela de conexão ilustrada no centro 24×24.
- Objetos propostos: 2 núcleos; 32 nós ligados em dois setores; 10 módulos virtuais, 3 pontes/túneis permitidos, 4 fontes fictícias.
- Materiais (9 famílias propostas, não texturas reais): Abismo espacial; terraço verde; estrutura azul; fluido azul/ciano; fluido adversário violeta; linha de energia fina branca; nó esférico verde; marcador circular emissivo; HUD carvão.
- Fase: Integrar setores, criar rota redundante, defender passagem, completar objetivo compartilhado.
- Regras: Redes podem crescer por setores, fluxo só em superfícies, conexões não equivalem a passarelas físicas. Conectores marcados têm limite por perfil.
- Teste: Testar perda de caminho, recálculo do grafo e estabilidade sem simular fluido no void.

### CW3-R8-09 | Creeper World 3: Arc Eternal — M09 | Bacia circular e núcleo central

- [Página de referência](https://advantagemoxa.weebly.com/creeper-world-3.html)
- Prévia medida: 384 × 384 px.
- Ambiente: Grande círculo roxo de fluido rodeado por anel de terreno verde, núcleo circular azul central e indicadores geométricos sobre o plano.
- Dimensões propostas: 128×128 células; diâmetro da bacia 86 células (107,5 m), anel externo 10 células de espessura; núcleo circular diâmetro 10 células; 7 níveis de altura.
- Objetos propostos: 1 estrutura central com raio 5 células; 1 anel de 28 nós; 4 grupos de objetivo; 12 módulos periféricos; 4 emissores.
- Materiais (9 famílias propostas, não texturas reais): Anel relva verde; borda areia; fluido violeta semiopaco; laje circular metal branco; anel núcleo azul emissivo; sinal verde luminoso; linha de rede branca; dispositivo metal vermelho; HUD cinza.
- Fase: Erguer anel periférico de rede, estabilizar fronteira, progredir para o objetivo central, drenar bacia.
- Regras: Projeção circular define só geometria e visual; massa do líquido é definida célula a célula; bloqueio por topografia e entidades fictícias; vitória registrada uma vez.
- Teste: Testar raio geométrico, interface, conservação do fluido e desafio com várias fontes.

### CW3-R8-10 | Creeper World 3: Arc Eternal — M10 | Tutorial Tempus e expansão por relevo

- [Página de referência](https://gigazine.net/gsc_news/en/20150719-creeper-world-3-arc-eternal/)
- Prévia medida: 384 × 384 px.
- Ambiente: Plano verde superior com núcleo azul, rede inicial de nós, faixa marrom embaixo e bordas de relevo marcadas.
- Dimensões propostas: 80×64 células; célula de 1,25 m; zona tutorial 28×24 células; 3 terraços de desnível 0,6 m; faixa marrom 20 células.
- Objetos propostos: 1 nó base 3×3; 12 conectores 1×1; 1 ponto de coleta 2×2; 2 módulos liberados em tutorial; 1 fonte simulada posterior.
- Materiais (9 famílias propostas, não texturas reais): Grama verde; solo ocre; contorno litológico cinza; pedra dispersa; núcleo ciano; nó verde; linha creme; painel de tutorial grafite; marcadores azul/branco.
- Fase: Ler instrução, posicionar nó em célula permitida, ligar à base, testar capacidade, liberar próxima ferramenta.
- Regras: Perfil tutorial mantém ações bloqueadas por objetivo; feedback para construção inválida; objetivos e dados do mapa versionados.
- Teste: Testar primeiro jogador, navegação por teclado, feedback, conexão e recomeço.

### CW3-R8-11 | Creeper World 3: Arc Eternal — M11 | Campo amplo em malhas de baixa e alta densidade

- [Página de referência](https://steamcommunity.com/app/280220)
- Prévia medida: 384 × 384 px.
- Ambiente: Topografia verde/azul com grande círculo preto vazio, centenas de ícones pequenos e redes em mapa extenso, plataformas elevadas.
- Dimensões propostas: 192×144 células (240×180 m virtuais); void diâmetro 28 células; 8 estratos de 0,5 m; setores de 24×24 células; regiões de densidade alta e baixa.
- Objetos propostos: 1 void circular; 3 bases, 80 conectores, 40 módulos virtuais, 12 fontes, 12 marcadores de objetivo, 8 regiões.
- Materiais (11 famílias propostas, não texturas reais): Relva em níveis; solo seco; contornos de altura; água decorativa azul; fluido adversário violeta; fluido aliado turquesa; void escuro; marcadores de energia verde; estrutura ciano; ícones de módulo magenta; HUD escuro.
- Fase: Missão longa: preparar três setores, conectar, resolver zonas simultâneas, revisar estado e buscar conclusão.
- Regras: Atualização em ticks, processamento de setores por dirty chunks, transferência de massa entre fronteiras, remoção de fonte por evento; sem reprocessar regiões quietas desnecessariamente.
- Teste: Testar 192×144, CPU/frame budget, consistência de ticks, checkpoint e recuperação.

### DDO-R8-01 | Death Dice Overdose — D01 | Jogo normal com dados e cápsulas

- [Página de referência](https://www.mobygames.com/game/39170/death-dice-overdose/screenshots/browser/453189/)
- Prévia medida: 512 × 512 px.
- Ambiente: Plano lateral 2D, céu em gradiente azul/amarelo, nuvens em camadas, vegetação baixa, calçada com perspectiva simples, banco, placa amarela de ônibus; dados brancos e cápsulas azuis/brancas aparecem no ar.
- Dimensões propostas: Canvas-alvo 1920×1080; mundo 24×13,5 u, chão y=0; largura 24 u; banco 2,2×0,8 u, placa 0,45 m de diâmetro visual virtual a 2,3 u; dado lado 1,1 u; cápsula 0,30×0,12 u.
- Objetos propostos: 1 faixa de chão, 1 rua decorativa, 1 banco, 1 poste circular, 3 camadas de vegetação, 2 camadas de nuvens, 1 avatar, spawn de cápsulas e 1–4 dados simultâneos no início.
- Materiais (14 famílias propostas, não texturas reais): Céu gradiente; nuvem branca; arbustos verdes; colina pastel; calçada bege; juntas diagonais; rua cinza; madeira banco; metal poste; disco amarelo placa; sprite dado branco; sprite cápsula ciano/branco; avatar traço escuro; HUD.
- Fase: Estado normal: spawn de cápsulas, dados suspensos, aviso de sombra, queda, impacto, limpeza e escalada temporal.
- Regras: Dados não empilham; jogador tem movimento lateral e pulo; cápsulas de energia fictícia aumentam o medidor; colisão de dado em queda com hitbox encerra rodada, piso e banco decorativo não bloqueiam sem regra.
- Teste: Testar hitbox, salto, coleta única, limpeza do dado, HUD e ritmo inicial de spawn.

### DDO-R8-02 | Death Dice Overdose — D02 | Menu original no ponto de ônibus

- [Página de referência](https://www.mobygames.com/game/39170/death-dice-overdose/screenshots/browser/453188/)
- Prévia medida: 512 × 512 px.
- Ambiente: Cenário idêntico com texto de título grande superior, três comandos no centro, personagem à esquerda, poste e banco; fundo de céu pastel.
- Dimensões propostas: Canvas 1920×1080, área segura 1600×900; título em retângulo 1000×150 px; botões 420×72 px com espaçamento 18 px; 1,25 u de margem lateral; avatar 1,6×0,55 u.
- Objetos propostos: 1 logo autoral novo; 3 botões principais (Jogar, Como jogar, Configurações); 1 seletor de acessibilidade; 1 personagem idle; 1 ponto de ônibus; 1 camada de paralaxe.
- Materiais (11 famílias propostas, não texturas reais): Céu gradiente; nuvens; arbustos; colina; calçada; rua; madeira; metal; placa circular; sprite personagem; tipografia e botões próprios.
- Fase: Menu: entrar, ajustar volume e redução de flashes, selecionar modo, iniciar partida, retornar; nenhuma simulação de perigo enquanto menu está ativo.
- Regras: Botão iniciar cria session_id e seed; configurações persistentes; nenhuma referência visual do original é copiada como asset; animação ornamental independente de estado de jogo.
- Teste: Testar foco teclado/touch, contraste, clique, resolução, modo reduzido e uma única criação de rodada.

### DDO-R8-03 | Death Dice Overdose — D03 | Estado psicodélico / placa dançante

- [Página de referência](https://www.mobygames.com/game/39170/death-dice-overdose/)
- Prévia medida: 512 × 512 px.
- Ambiente: Mesmo cenário lateral sob filtro de cores saturadas; ondas espirais, faixas luminosas verdes, azuis e amarelas, chão magenta, dados/bloquinhos estilizados com expressões, avatar e placa em movimento.
- Dimensões propostas: 24×13,5 u, mesmo chão y=0; placa pivô no pé, oscilação proposta ±12°, 0,5–1 ciclo/s; onda decorativa 3–8 u; raio visual de partículas 0,1–0,3 u; overlays em 1920×1080 sem mudar hitboxes.
- Objetos propostos: 1 avatar; 1 poste com rig de rotação visual; 1 banco; 2 nuvens deformadas; 3 faixas de luz; 1 camada de bloom; 1 alerta de medidor; 2–6 dados no modo avançado.
- Materiais (10 famílias propostas, não texturas reais): Gradiente neon ciano/amarelo; espiral azul; solo magenta; nuvem estilizada; madeira e metal com tint visual; placa emissiva amarela; dados com atlas de expressões; cápsula luminescente; partículas aditivas; HUD com alto contraste.
- Fase: Medidor ultrapassa limiar 75%, transição 0,4 s para estado visual intenso, trilha sonora eletrônica original opcional, eventos e retorno após medidor abaixo de limiar de saída.
- Regras: Histerese evita piscar perto do limite; efeito visual não desloca colisões; música deve ser original licenciada/autoral, não reproduzir faixa do jogo; reduzir movimento, flashes e distorção sem alterar pontuação.
- Teste: Testar limiar, proteção contra troca rápida, pausa, opções de acessibilidade e colisão independente do shader.

### DDO-R8-04 | Death Dice Overdose — D04 | Dupla de dados em queda

- [Página de referência](https://www.jeux.org/jeu/death-dice-overdose.html)
- Prévia medida: 512 × 512 px.
- Ambiente: Personagem perto do poste, dois dados brancos em alturas diferentes, banco, céu limpo e calçada; cenário fixo com deslocamento horizontal.
- Dimensões propostas: Mundo 24×13,5 u, ambos dados lado 1,1–1,4 u; spawn entre y=9 e 12 u; velocidade vertical proposta 3–9 u/s no início e teto 14 u/s; avatar altura 1,65 u, largura 0,55 u; pulo até 2,2 u.
- Objetos propostos: 1 avatar; 1 poste; 1 banco; 2 dados normais ativos, 2 sombras preditivas, 4 posições virtuais candidatas de spawn e cápsulas ocasionais.
- Materiais (12 famílias propostas, não texturas reais): Céu suave; nuvens; grama; chão concreto bege; faixa cinza de rua; madeira banco; metal poste; placa amarela; dado branco com pontos; avatar; sombra translúcida; HUD.
- Fase: Começar em ritmo baixo, gerar segundo dado antes de expirar primeiro, avisar área de impacto, saltar ou deslocar-se, sobreviver à sequência.
- Regras: Não gerar bloqueio inevitável: validar pelo menos uma faixa segura e tempo de reação. Dados podem quicar brevemente, manter perigo só em estados definidos; após aterrissagem desaparecem em 0,6–1,2 s no perfil proposto.
- Teste: Testar duas quedas, interseção no tempo, limpeza, pulo e sinais sem depender da cor.

### DDO-R8-05 | Death Dice Overdose — D05 | Dado escuro especial e fim da rodada

- [Página de referência](https://www.mobygames.com/game/39170/death-dice-overdose/)
- Prévia medida: 512 × 512 px.
- Ambiente: Dado negro próximo à região central, cápsulas suspensas e personagem caído sob placa/banco; a imagem documenta falha arcade em representação estilizada, sem inferir evento específico de dano além do visível.
- Dimensões propostas: Mundo 24×13,5 u; dado especial lado 1,35 u; alerta de 0,6–1,0 s; onda de efeito visual limitada a 14 u de cada lado; altura de obstáculo virtual 0,6–1,1 u; animação de derrota 0,7 s.
- Objetos propostos: 1 dado especial, 1 avatar, 1 faixa de sombra, 1 poste, 1 banco, 4 cápsulas possíveis (evento de recompensa), 2 ondas no evento de obstáculos, painel resultado.
- Materiais (12 famílias propostas, não texturas reais): Céu pastel; nuvens; grama; calçada; rua; banco madeira; metal; placa amarela; dado escuro emissivo; cápsula azul/branca; efeito de derrota abstrato não gráfico; HUD.
- Fase: Dado escuro anuncia evento, resolve uma ação sorteada por seed, resultado imediato ou indicador antecipado; se o avatar perder, congelar rodada e abrir resumo.
- Regras: Recompensa pode soltar várias cápsulas; eventos fictícios incluem onda de obstáculos sinalizada, rajada de caixas, alteração de ar, aceleração temporária, pausa curta. Cada evento tem precondições e janela para escapar; nenhum efeito gera perda inevitável.
- Teste: Repetir evento por seed, testar cancelamento ao morrer, capacidade de escapar, contagem de score e reiniciar sem entidades antigas.

### R8-HOLE-04 | Hole.io — Final de rodada

- [Página de referência](https://macsources.com/hole-io-ios-game-review/)
- Prévia medida: 512 × 512 px.
- Ambiente: Cidade de quarteirões, buraco central grande e cronômetro em contagem regressiva.
- Dimensões propostas: 180×180 u; rua 12 u; quadra 30×30; buraco Ø2–15 u.
- Objetos propostos: 9 quadras; 36 edifícios; 8 carros; 20 itens pequenos; 6 buracos; 1 HUD
- Materiais (8 famílias propostas, não texturas reais): Asfalto cinza; faixa branca; passeio claro; fachadas pastel; cobertura telha; gramado; aro neon; poço preto
- Fase: Partida final: diâmetro permite consumir classes grandes; placar e timer.
- Regras: integradas à fase anterior.
- Teste: Verificar coleta única, limiar de volume e empate ao zerar.

### R8-HOLE-05 | Hole.io — Consumo de prédio

- [Página de referência](https://latest.favdojo.com/explore/game/io-voodoo-holeio.html)
- Prévia medida: 384 × 384 px.
- Ambiente: Quadra urbana vista elevada; edifício inclinado cai na abertura circular, avenida e parque.
- Dimensões propostas: 120×120 u; casas 6×6×8; calçada 2; raio mínimo de coleta 4u equiv.
- Objetos propostos: 4 quadras; 20 casas; 12 carros; 16 itens de mobiliário; 1 buraco
- Materiais (8 famílias propostas, não texturas reais): Asfalto; concreto; parede pintada; telhado plano; vidro azul; grama; aro amarelo; interior preto
- Fase: Verificar dimensão do alvo antes de confirmar ingestão; animação de queda distinta de pontuação.
- Regras: integradas à fase anterior.
- Teste: Teste alvo maior, igual e menor sem dupla pontuação.

### R8-HOLE-07 | Hole.io — Missão de mobiliário

- [Página de referência](https://infonet.tistory.com/1604)
- Prévia medida: 384 × 384 px.
- Ambiente: Painel de missão e círculo sobre quadra de prédios, rua e mobiliário; barra de progresso.
- Dimensões propostas: 100×100 u; poste 0,3×3u; carro 2×4u; buraco inicial Ø1,8u.
- Objetos propostos: 6 quadras; 20 postes; 10 carros; 12 casas; 1 missão
- Materiais (8 famílias propostas, não texturas reais): Asfalto; passeio; metal de poste; plástico do mobiliário; vidro; reboco; aro ciano; painel cinza
- Fase: Objetivo opcional com contador de postes, independente de score geral.
- Regras: integradas à fase anterior.
- Teste: Contador 0→20 após 20 IDs distintos, sem perder após seed/reinício.

### R8-HOLE-08 | Hole.io — Disputa no cruzamento

- [Página de referência](https://www.pocketgamer.com/hole-io/hole-io-cheats-and-tips-everything-you-need-to-know-about-hole-io/)
- Prévia medida: 384 × 384 px.
- Ambiente: Dois buracos com nomes e aros coloridos em rua entre casas e árvores.
- Dimensões propostas: 90×90 u; cruzamento 10×10; casas 5×5×8; buracos Ø2–6u.
- Objetos propostos: 2 agentes; 8 casas; 12 árvores; 10 veículos; 2 placas
- Materiais (8 famílias propostas, não texturas reais): Asfalto azul-cinza; faixa; reboco; telhado; copa árvore; tronco; aros coloridos; sombra
- Fase: Disputa de proximidade sem absorver outro competidor até condição de porte definida.
- Regras: integradas à fase anterior.
- Teste: Conflito no mesmo tick resolve por ID / métrica determinista.

### R8-HOLE-11 | Hole.io — Fim com leaderboard

- [Página de referência](https://apps.microsoft.com/detail/9pdxcgzvsvsv?gl=US&hl=en-US)
- Prévia medida: 384 × 384 px.
- Ambiente: Vista elevada de cidade colorida, buraco ao lado dos prédios, lista de pontos lateral.
- Dimensões propostas: 150×150 u; quadra 25×25; visual de 3×3 quadras; buraco Ø4–10.
- Objetos propostos: 24 edifícios; 15 carros; 12 árvores; 4 agentes; 1 painel
- Materiais (8 famílias propostas, não texturas reais): Asfalto escuro; passeio; fachada ocre; fachada azul; telhado; grama; aro; HUD
- Fase: Coleta de itens e classificação em tempo virtual.
- Regras: integradas à fase anterior.
- Teste: Sorting por score, desempate documentado e congelamento no fim.

### R8-HOLE-12 | Hole.io — Reta urbana curta

- [Página de referência](https://www.pocketgamer.com/hole-io/hole-io-cheats-and-tips-everything-you-need-to-know-about-hole-io/)
- Prévia medida: 384 × 384 px.
- Ambiente: Buraco laranja engole pequeno prédio; rua alinhada e torres quadradas azuis/cinzas.
- Dimensões propostas: 120×80 u; via 14; prédios 8×8×12; buraco Ø3–12.
- Objetos propostos: 12 prédios; 8 veículos; 4 parques; 3 agentes; 1 timer
- Materiais (8 famílias propostas, não texturas reais): Metal/vidro azul; reboco laranja; asfalto; concreto; grama; faixa; aro laranja; sombra
- Fase: Sequência de ingestões aumenta diâmetro em limiares e habilita prédios mais altos.
- Regras: integradas à fase anterior.
- Teste: Testar 4 níveis, mudança de collider e visual coerentes.

### R8-HOLE_MORE-01 | Hole.io — Combo de absorção

- [Página de referência](https://play.google.com/store/apps/details?id=io.voodoo.holeio)
- Prévia medida: 512 × 512 px.
- Ambiente: Arena vista superior, abertura grande com UI expressiva e cidade estilizada.
- Dimensões propostas: 200×160 u; largura via 12; buraco Ø3–18; zona de combo 3s.
- Objetos propostos: 30 edifícios; 24 veículos; 8 agentes; 1 indicador de combo
- Materiais (8 famílias propostas, não texturas reais): Asfalto; passeio; fachada low-poly; vidro; telhado; vegetação; aro coral; brilho de evento
- Fase: Combo autoral por coletas distintas próximas no tempo e animação de feedback.
- Regras: integradas à fase anterior.
- Teste: Contar somente IDs únicos, combo expira e não multiplica a coleção.

### R8-HOLE_MORE-05 | Hole.io — Prédio e carros pequenos

- [Página de referência](https://lifelonglabs.org/how-to-play-holeio)
- Prévia medida: 512 × 512 px.
- Ambiente: Edifício marrom em queda dentro do buraco amarelo, carros azuis nas bordas.
- Dimensões propostas: 80×80 u; casa 5×5×7; carro 2×4; abertura Ø6.
- Objetos propostos: 12 casas; 10 carros; 8 postes; 1 buraco; 1 cue +1
- Materiais (8 famílias propostas, não texturas reais): Asfalto; faixa; concreto; tijolo; vidro; metal pintado; aro; poço
- Fase: Separar raio de elegibilidade da animação física do item ingerido.
- Regras: integradas à fase anterior.
- Teste: Verificar contabilização antes/depois de animação e colisão desligada após ingestão.

### R8-HOLE_MORE-10 | Hole.io — Passagem de dois competidores

- [Página de referência](https://peakd.com/%40putrapetir/hole-io-eat-the-world)
- Prévia medida: 512 × 512 px.
- Ambiente: Buracos verde/laranja em cruzamento de quadras e prédios de alturas distintas.
- Dimensões propostas: 100×100 u; via 10; esquina raio 3; buracos Ø2–8.
- Objetos propostos: 2 agentes; 16 prédios; 15 itens; 10 árvores; 4 ruas
- Materiais (8 famílias propostas, não texturas reais): Asfalto; concreto; reboco; telha; copa; aros verde/laranja; sombra; HUD
- Fase: Agentes bot usam mesma regra de locomoção/coleta e observação local.
- Regras: integradas à fase anterior.
- Teste: Testar simulação de dois agentes sem informação privilegiada.

### R8-HOLE_MORE-12 | Hole.io — Prédio laranja e múltiplos buracos

- [Página de referência](https://hole-io.de.softonic.com/iphone)
- Prévia medida: 512 × 512 px.
- Ambiente: Cidade quadriculada, três círculos coloridos, timer e classificação.
- Dimensões propostas: 160×160 u; quadra 32×32; buracos Ø2–14.
- Objetos propostos: 3 agentes; 24 prédios; 16 carros; 20 itens; 1 timer
- Materiais (9 famílias propostas, não texturas reais): Asfalto; piso; fachada laranja; vidro azul; telhado; grama; aro verde; aro laranja; aro azul
- Fase: Final competitivo com mudança de porte por itens e colisão por círculos.
- Regras: integradas à fase anterior.
- Teste: Teste final determinístico, contagens e tela de resumo.

### R8-HOLLOW-01 | Hollow Knight — Greenpath | corredor vegetal

- [Página de referência](https://www.waivio.com/%40pravesh0/defeating-the-massive-moss-charger-in-greenpathor-hollow-knight-gameplay)
- Prévia medida: 512 × 512 px.
- Ambiente: Plataforma de pedra musgosa, arcos ao fundo, folhagem e luz fria; avatar pequeno.
- Dimensões propostas: 48×24 u; piso y0; avatar 1,2u; aberturas 3–5u.
- Objetos propostos: 1 avatar; 2 plataformas; 4 arcos; 8 tufos; 2 criaturas; 3 luzes
- Materiais (8 famílias propostas, não texturas reais): Atlas rocha; musgo; arco; silhueta folha; fundo teal; partículas; avatar; HUD
- Fase: Deslocamento lateral, salto e colisão modular em superfícies.
- Regras: integradas à fase anterior.
- Teste: Testar travessia e culling de camadas sem alterar collider.

### R8-HOLLOW-02 | Hollow Knight — Câmara de encontro

- [Página de referência](https://brunch.co.kr/%40seointaek/2)
- Prévia medida: 512 × 512 px.
- Ambiente: Interior escuro com pilares arqueados e personagem frente a figura maior, efeitos claros.
- Dimensões propostas: 30×18 u; arco 8u; avatar 1,2u; criatura 3u.
- Objetos propostos: 1 avatar; 1 criatura; 6 pilares; 1 piso; 2 portas; 4 FX
- Materiais (7 famílias propostas, não texturas reais): Calcário escuro; piso; ornamento; fundo sombra; atlas avatar; atlas criatura; brilho branco
- Fase: Encontro fechado: portas e estado do adversário coordenam entrada e saída.
- Regras: integradas à fase anterior.
- Teste: Testar reset e feedback; não atravessar limites.

### R8-HOLLOW-03 | Hollow Knight — Caverna de fungos

- [Página de referência](https://indienova.com/game/hollow-knight)
- Prévia medida: 512 × 512 px.
- Ambiente: Caverna azul escura, plataformas trincadas, partículas luminescentes.
- Dimensões propostas: 36×24 u; 4 plataformas com vãos 2–5u; teto 20u.
- Objetos propostos: 1 avatar; 4 plataformas; 3 fungos; 3 emissores visuais
- Materiais (6 famílias propostas, não texturas reais): Atlas pedra; fungo; esporo; fundo azul; avatar; FX
- Fase: Exploração vertical e lateral com plataformas de altura variável.
- Regras: integradas à fase anterior.
- Teste: Testar salto máximo e rota alcançável.

### R8-HOLLOW-04 | Hollow Knight — Cruzamentos esquecidos

- [Página de referência](https://videogamerspod.com/episodes-old/hollow-knight)
- Prévia medida: 512 × 512 px.
- Ambiente: Corredor frio, pilares de pedra e névoa, formas redondas e arcos.
- Dimensões propostas: 40×20 u; 6 arcos de 4u; corredor 3u; degraus 0,8u.
- Objetos propostos: 1 avatar; 3 criaturas; 6 arcos; 4 pisos; 2 portas
- Materiais (7 famílias propostas, não texturas reais): Atlas pedra azul; rachadura; fungo; névoa; avatar; criatura; HUD
- Fase: Corredor entre salas e reentrada do mundo.
- Regras: integradas à fase anterior.
- Teste: Teste persistência de portas e checkpoint.

### R8-HOLLOW-05 | Hollow Knight — Pilar e espinhos

- [Página de referência](https://peakd.com/hive-140217/%40pravesh0/uncovering-the-secrets-of-deepnest-found-the-tram-pass-or-hollow-knight)
- Prévia medida: 512 × 512 px.
- Ambiente: Caverna escura vertical, pilar alto com borda serrilhada e avatar acima.
- Dimensões propostas: 20×32 u; pilar 3×14u; zona de espinho 0,35u; vão 4u.
- Objetos propostos: 1 avatar; 3 pilares; 5 zonas de espinho; 4 plataformas
- Materiais (6 famílias propostas, não texturas reais): Rocha escura; espinho; fundo preto; FX brilho; avatar; grade collider
- Fase: Desafio de plataforma vertical com perigo sinalizado e salto.
- Regras: integradas à fase anterior.
- Teste: Testar altura, reset em superfície segura e colisão.

### R8-HOLLOW-06 | Hollow Knight — Arena vegetal circular

- [Página de referência](https://www.monster-soluce.com/jeux/hollow-knight/guide-solution/hornet-protectrice)
- Prévia medida: 512 × 512 px.
- Ambiente: Arcos e pilares ornamentais, esporos no fundo, duas figuras em uma arena com vegetação.
- Dimensões propostas: 32×18 u; piso plano; arcos 10u; câmera fixa; avatar 1,2u.
- Objetos propostos: 1 avatar; 1 agente; 4 pilares; 8 flores; 2 portas; 1 arena
- Materiais (8 famílias propostas, não texturas reais): Pedra esculpida; musgo; folha; luz teal; esporo; avatar; agente; FX
- Fase: Regras de encontro e janelas de resposta legíveis.
- Regras: integradas à fase anterior.
- Teste: Testar avanço/resultado, câmera e saída após término.

### R8-HOLLOW-07 | Hollow Knight — Cristais e brilho intenso

- [Página de referência](https://www.todojuegos.cl/Productos/NSWI/Hollow-Knight/)
- Prévia medida: 512 × 512 px.
- Ambiente: Caverna em púrpura e azul, cristais afiados e feixe luminoso destacado.
- Dimensões propostas: 40×22 u; cristais 1–3u; 5 plataformas com vãos 3u.
- Objetos propostos: 1 avatar; 5 plataformas; 12 cristais; 1 evento luminoso
- Materiais (7 famílias propostas, não texturas reais): Cristal violeta; rocha; fundo azul; emissão rosa; partículas; avatar; HUD
- Fase: Deslocamento rápido e área temporária de perigo visual.
- Regras: integradas à fase anterior.
- Teste: Testar aviso, colisão e modo sem flashes.

### R8-HOLLOW-08 | Hollow Knight — Parede e fungos

- [Página de referência](https://www.monster-soluce.com/jeux/hollow-knight/guide-solution/traversee-de-la-caverne-nocive)
- Prévia medida: 512 × 512 px.
- Ambiente: Avatar aderido à parede escura acima de vegetação bioluminescente.
- Dimensões propostas: 22×28 u; parede 18u; nicho 6u; plataforma 3u.
- Objetos propostos: 1 avatar; 2 paredes; 6 fungos; 2 plataformas; 1 criatura
- Materiais (6 famílias propostas, não texturas reais): Rocha modular; fungo colorido; esporo; fundo degradê; avatar; criatura
- Fase: Escalada e salto entre superfícies sob regras de energia/aderência.
- Regras: integradas à fase anterior.
- Teste: Testar saída do collider, pulo e área segura.

### R8-HOLLOW-09 | Hollow Knight — Câmara de estruturas espiraladas

- [Página de referência](https://hollowknight.wiki/w/File%3AScreenshot_HK_Forgotten_Crossroads_Grey.png)
- Prévia medida: 512 × 512 px.
- Ambiente: Pedra escura em formas enroladas, bolsões luminescentes laranja e plataforma de entrada.
- Dimensões propostas: 36×20 u; espiral Ø6u; plataforma 5u; vão 3u.
- Objetos propostos: 1 avatar; 3 espirais; 6 pontos de luz; 4 plataformas; 2 criaturas
- Materiais (6 famílias propostas, não texturas reais): Atlas pedra; espiral; emissão laranja; fundo cinza-azul; avatar; criatura
- Fase: Passagem atmosférica e iluminação localizada.
- Regras: integradas à fase anterior.
- Teste: Testar leitura de degrau e câmera sem oclusão crítica.

### R8-HOLLOW-10 | Hollow Knight — Caverna de folhas gigantes

- [Página de referência](https://ghgames.com.br/resenha-soulslike/)
- Prévia medida: 512 × 512 px.
- Ambiente: Folhagem suspensa, estalactites, plataforma coberta e partículas no ar.
- Dimensões propostas: 42×22 u; folhas 2–5u; piso contínuo com 3 vãos.
- Objetos propostos: 1 avatar; 8 plantas; 5 plataformas; 10 partículas instanciadas
- Materiais (6 famílias propostas, não texturas reais): Atlas folha; rocha; musgo; fundo teal; partículas; avatar
- Fase: Plataformas naturais e exploração com parallax.
- Regras: integradas à fase anterior.
- Teste: Teste de legibilidade dos pisos e desempenho de instâncias.

### R8-POKEMON-02 | Pokémon Scarlet / Violet — Exploração em campina

- [Página de referência](https://hot.game/en/game/Pokemon-Scarlet)
- Prévia medida: 512 × 512 px.
- Ambiente: Treinador em campo com grama alta, colinas e castelo distante, menu lateral.
- Dimensões propostas: 600×400 m proposta; caminho 4m; árvore 4–8m; avatar 1,6m.
- Objetos propostos: 1 avatar; 6 criaturas; 20 árvores; 1 castelo distante; 4 zonas de grama
- Materiais (8 famílias propostas, não texturas reais): Grama; terra; pedra; folhagem; tronco; céu; tecido/avatar; HUD
- Fase: Exploração e presença de criaturas por região; UI mostra equipe.
- Regras: integradas à fase anterior.
- Teste: Testar streaming, seed de spawn e transição para encontro.

### R8-POKEMON-03 | Pokémon Scarlet / Violet — Avenida urbana noturna

- [Página de referência](https://www.nintendolife.com/guides/pokemon-scarlet-and-violet-levincia-gym-electric-badge-how-to-beat-leader-iono)
- Prévia medida: 512 × 512 px.
- Ambiente: Cidade com edifícios, luzes azuis/amarelas e avatar numa avenida.
- Dimensões propostas: 200×160m; avenida 12m; edifícios 10–24m; passeio 3m.
- Objetos propostos: 1 avatar; 20 edifícios; 12 postes; 6 NPCs; 1 praça
- Materiais (7 famílias propostas, não texturas reais): Asfalto; concreto; reboco; vidro; letreiro emissivo; vegetação; UI
- Fase: Exploração urbana, interação contextual e troca de zona.
- Regras: integradas à fase anterior.
- Teste: Testar iluminação, pedestres e limites sem bloquear rotas.

### R8-POKEMON-04 | Pokémon Scarlet / Violet — Campina ao entardecer

- [Página de referência](https://nuzlockeuniversity.ca/2023/03/24/easiest-and-hardest-pokemon-games-to-nuzlocke-tier-list/)
- Prévia medida: 512 × 512 px.
- Ambiente: Avatar diante de grande castelo iluminado ao longe, vegetação e colinas.
- Dimensões propostas: 800×500m; colina 35m; castelo 80×55m escala proposta.
- Objetos propostos: 1 avatar; 1 companheiro; 6 colinas; 30 árvores; 1 landmark
- Materiais (7 famílias propostas, não texturas reais): Grama; rocha; neblina; céu gradient; pedra do castelo; luz janela; avatar
- Fase: Deslocamento livre com mudança de luminosidade no tempo.
- Regras: integradas à fase anterior.
- Teste: Testar LOD e dia/noite sem alterar objetivos.

### R8-POKEMON-05 | Pokémon Scarlet / Violet — Desafio no gramado

- [Página de referência](https://www.pokemon.co.jp/ex/sv/ja/story/220907_02/)
- Prévia medida: 512 × 512 px.
- Ambiente: Avatar e criatura solar entre aros coloridos, palmeiras e piscina ao fundo.
- Dimensões propostas: 50×40m; anel Ø2m; piscina 12×6m; palmeira 5m.
- Objetos propostos: 1 avatar; 1 criatura; 5 anéis; 6 palmeiras; 1 piscina; 3 bancos
- Materiais (8 famílias propostas, não texturas reais): Grama; cimento; água; folha; tronco; aro colorido; criatura; HUD
- Fase: Objetivo lúdico regional baseado em pontos de interação.
- Regras: integradas à fase anterior.
- Teste: Testar sequência, registro único e saída após conclusão.

### R8-POKEMON-07 | Pokémon Scarlet / Violet — Encontro no mundo aberto

- [Página de referência](https://www.famitsu.com/news/202211/15282766.html)
- Prévia medida: 512 × 512 px.
- Ambiente: Treinador em campo verde junto de criatura selvagem, indicadores no HUD.
- Dimensões propostas: 28×20m de arena contextual; avatar 1,6m; criatura 2m; faixa segura 4m.
- Objetos propostos: 1 treinador; 1 criatura aliada; 1 selvagem; 6 tufos; 1 HUD
- Materiais (7 famílias propostas, não texturas reais): Grama; solo; rocha; atlas criaturas; tecido; céu; painel
- Fase: Entrada do encontro a partir da exploração sem perder posição de mundo.
- Regras: integradas à fase anterior.
- Teste: Testar interação duplicada, saída e devolução da câmera.

### R8-POKEMON-08 | Pokémon Scarlet / Violet — Visão sobre cidade costeira

- [Página de referência](https://www.jagaimogameblog.com/entry/PocketMonsterSkarletViolet_TimeOperation)
- Prévia medida: 384 × 384 px.
- Ambiente: Treinador montado, vista panorâmica de praia, casas e edifício circular.
- Dimensões propostas: 300×220m; costa 120m; via 8m; montaria 2,2×1m.
- Objetos propostos: 1 avatar; 1 montaria; 16 casas; 1 centro; 10 palmeiras; 1 litoral
- Materiais (8 famílias propostas, não texturas reais): Areia; água; asfalto; reboco; vidro; faixa; folhagem; atlas montaria
- Fase: Locomoção montada e transição urbana planejada.
- Regras: integradas à fase anterior.
- Teste: Testar acordar/desmontar, colisão costeira e culling.

### R8-POKEMON-09 | Pokémon Scarlet / Violet — Trilha ensolarada

- [Página de referência](https://www.actugaming.net/pokemon-ecarlate-violet-intrigues-519956/)
- Prévia medida: 512 × 512 px.
- Ambiente: Avatar segue caminho de terra, grama e criatura ao fundo sinalizada.
- Dimensões propostas: 120×80m; caminho 4m; borda vegetal 10m; ponto de encontro 8m.
- Objetos propostos: 1 avatar; 3 criaturas; 8 tufos; 1 trilha; 2 rochas
- Materiais (7 famílias propostas, não texturas reais): Solo; grama; folhagem; rocha; céu; criatura; sinal de interação
- Fase: Interação com criatura selvagem por distância e ação explícita.
- Regras: integradas à fase anterior.
- Teste: Testar marcador, retorno ao mundo e seed.

### R8-POKEMON_MORE-02 | Pokémon Scarlet / Violet — Duelo na vertente

- [Página de referência](https://serebii.net/scarletviolet/pics.shtml)
- Prévia medida: 512 × 512 px.
- Ambiente: Confronto em terreno gramado e menu de habilidades à direita.
- Dimensões propostas: 24×18m; separação de protagonistas 5m; raio de câmera 8m.
- Objetos propostos: 2 criaturas; 1 treinador; 4 arbustos; 1 painel de habilidades
- Materiais (6 famílias propostas, não texturas reais): Grama; terra; céu; atlas criaturas; FX; painel HUD
- Fase: Combate RPG por ação selecionada e turno resolvido em ordem.
- Regras: integradas à fase anterior.
- Teste: Testar custo, ordem, cancelamento e término.

### R8-POKEMON_MORE-04 | Pokémon Scarlet / Violet — Duelo japonês em campo

- [Página de referência](https://www.pokemon.co.jp/ex/sv/ja/story/220803_01/)
- Prévia medida: 512 × 512 px.
- Ambiente: Dois personagens no campo, bordas rochosas e menu com quatro alternativas.
- Dimensões propostas: 30×24m; elevação 3m; distância entre criaturas 6m.
- Objetos propostos: 2 criaturas; 2 rochas; 1 avatar; 1 painel
- Materiais (7 famílias propostas, não texturas reais): Ground grama; rocha; céu; criatura A; criatura B; HUD; FX
- Fase: Comando de seleção, ação, bolsa ou retorno dentro da regra do protótipo.
- Regras: integradas à fase anterior.
- Teste: Testar menus, turnos e ação inválida.

### R8-POKEMON_MORE-09 | Pokémon Scarlet / Violet — Encontro lacustre

- [Página de referência](https://note.com/sweetpotato14/n/nb16326efb568)
- Prévia medida: 512 × 512 px.
- Ambiente: Plano de água, criatura sobre a superfície, chuva e HUD de captura.
- Dimensões propostas: 60×45m; plataforma de água 12×12; criatura 2m; margem 3m.
- Objetos propostos: 1 avatar; 2 criaturas; 1 água; 5 rochas; 1 menu
- Materiais (6 famílias propostas, não texturas reais): Água animada; chuva; nuvens; rocha; criaturas; UI
- Fase: Captura ficcional como ação de RPG com recursos e chance do perfil.
- Regras: integradas à fase anterior.
- Teste: Testar consumo único do item, saída elegante e seed.

### R8-YUGIOH-01 | Yu-Gi-Oh! Master Duel — Tabuleiro competitivo

- [Página de referência](https://twitter.com/kou_sbm)
- Prévia medida: 384 × 384 px.
- Ambiente: Campo digital simétrico, cartas dispostas, HUD de vida e mão inferior.
- Dimensões propostas: Tabuleiro 12×8 u; slot 0,8×1,2 u; câmera ortográfica pitch 55°; canvas 1920×1080.
- Objetos propostos: 2 lados; 10 slots centrais; zonas auxiliares; 1 mão por lado; 1 painel
- Materiais (6 famílias propostas, não texturas reais): Padrão pedra/metal; contorno slot; ilustração carta autoral; verso; brilho seleção; HUD
- Fase: Resolução de ação a partir de cartas permitidas e campo versionado.
- Regras: integradas à fase anterior.
- Teste: Testar estado das zonas, mão e contador.

### R8-YUGIOH-02 | Yu-Gi-Oh! Master Duel — Partida solo

- [Página de referência](https://www.gamewatcher.com/news/yu-gi-oh-master-duel-solo-mode-teaches-mechanics-lore)
- Prévia medida: 384 × 384 px.
- Ambiente: Tabuleiro de modo tutorial, cartas abertas, cartas posicionadas e textos.
- Dimensões propostas: 12×8u; slots 0,8×1,2; painel 420×360px.
- Objetos propostos: 2 campos; 5 zonas centrais/lado; mão; 1 bot; 1 painel
- Materiais (6 famílias propostas, não texturas reais): Material de arena; atlas carta; verso; slot; brilho; painel
- Fase: Tutorial por etapas, adversário de simulação sujeito às mesmas regras.
- Regras: integradas à fase anterior.
- Teste: Testar decisão do bot e acesso restrito a campos visíveis.

### R8-YUGIOH-03 | Yu-Gi-Oh! Master Duel — Fase de ação

- [Página de referência](https://www.fayerwayer.com/entretenimiento/2022/02/03/yu-gi-oh-master-duel-desde-hoy-esta-disponible-en-todo-el-mundo-para-ios-y-android/)
- Prévia medida: 384 × 384 px.
- Ambiente: Campo metálico e seta luminosa de interação; cartas e pontos de vida.
- Dimensões propostas: 12×8u; faixa central 2u; seta 0,15u; HUD lateral.
- Objetos propostos: 2 lados; 10 slots; 1 seta; 2 vidas; 1 marcador de fase
- Materiais (5 famílias propostas, não texturas reais): Metal escovado; geometrias do piso; atlas carta; seta emissiva; UI
- Fase: Comandos são ações legais da fase; animação sinaliza alvo do jogo.
- Regras: integradas à fase anterior.
- Teste: Testar ação inválida, ordem e resultado da transação.

### R8-YUGIOH-04 | Yu-Gi-Oh! Master Duel — Campo com três criaturas

- [Página de referência](https://www.gamerbraves.com/yugioh-master-duel-is-teaching-people-the-busted-joy-of-yugioh-whether-they-want-it-or-not/)
- Prévia medida: 384 × 384 px.
- Ambiente: Três cartas abertas em sequência, campo com posições e mão.
- Dimensões propostas: 12×8u; slots de 0,8×1,2; espaço 0,12u.
- Objetos propostos: 10 slots centrais; 3 instâncias iniciais em um lado; 2 mãos; 1 HUD
- Materiais (6 famílias propostas, não texturas reais): Tabuleiro; textura de moldura; atlas de cartas; verso; destaque; UI
- Fase: Validar ocupação, substituição e limites configuráveis por perfil.
- Regras: integradas à fase anterior.
- Teste: Testar slot ocupado/rejeição e retorno da mão.

### R8-YUGIOH-05 | Yu-Gi-Oh! Master Duel — Campo com múltiplas invocações

- [Página de referência](https://mygame8.jp/games/yugioh-masterduel/9ea541337d431c7412ef)
- Prévia medida: 384 × 384 px.
- Ambiente: Campo ocupado por quatro cartas, valores acima e painel de fase.
- Dimensões propostas: 12×8u; área central 4×5,4u; texto mínimo 16px.
- Objetos propostos: 4 cartas iniciais; 10 slots; 1 coleção; 2 marcadores vida
- Materiais (6 famílias propostas, não texturas reais): Metal/pedra; slot; carta; verso; efeito de entrada; HUD
- Fase: Encadear efeitos autorizados de cartas numa fila determinística.
- Regras: integradas à fase anterior.
- Teste: Testar cadeia, efeitos simultâneos, cancelamento e logs.

### R8-YUGIOH-06 | Yu-Gi-Oh! Master Duel — Construção de cadeia

- [Página de referência](https://note.com/lucky_plover404/n/na9b7cfbb0c28)
- Prévia medida: 384 × 384 px.
- Ambiente: Campo com várias cartas abertas e mão inferior, geometria simétrica.
- Dimensões propostas: 12×8u; slot 0,8×1,2; distância 0,12u.
- Objetos propostos: 5 cartas iniciais; 10 slots; 2 mãos; 1 contador de cadeia
- Materiais (6 famílias propostas, não texturas reais): Tabuleiro; bordas; atlas carta; verso; brilho azul; HUD
- Fase: Estados de carta e resolução em fila; não misturar animações e efeito real.
- Regras: integradas à fase anterior.
- Teste: Testar reversão de ação e mesma seed.

### R8-YUGIOH-07 | Yu-Gi-Oh! Master Duel — Fase de compra

- [Página de referência](https://twitter.com/kou_sbm)
- Prévia medida: 384 × 384 px.
- Ambiente: Campo com pontos de vida distintos e prompt de fase.
- Dimensões propostas: 12×8u; zonas de deck 1×1,3; tooltip 300×160px.
- Objetos propostos: 2 decks; 2 mãos; 10 slots; 1 prompt; 2 indicadores
- Materiais (6 famílias propostas, não texturas reais): Plataforma; slot; verso; carta; tooltip; HUD
- Fase: Compra vinculada à fase e esgotamento tratado pelo perfil.
- Regras: integradas à fase anterior.
- Teste: Testar deck vazio, restrição e mudança de turno.

### R8-YUGIOH-08 | Yu-Gi-Oh! Master Duel — Inspeção de carta

- [Página de referência](https://note.com/ytk_note/n/n4d053eb897e9)
- Prévia medida: 384 × 384 px.
- Ambiente: Card detalhado à esquerda, campo parcialmente vazio e descrição.
- Dimensões propostas: 12×8u; painel 460×700px; miniatura carta 90×135px.
- Objetos propostos: 1 detalhe ampliado; 10 slots; 1 mão; 1 caixa de texto
- Materiais (6 famílias propostas, não texturas reais): Tabuleiro; atlas cartas; moldura; UI; seleção; texto
- Fase: Inspeção não causa alteração de estado, zoom acessível.
- Regras: integradas à fase anterior.
- Teste: Testar teclado, seleção e fechamento sem consumir recurso.

### R8-YUGIOH-09 | Yu-Gi-Oh! Master Duel — Campo contra uma criatura

- [Página de referência](https://note.com/shiki_duelist/n/n624ad64ec8fa)
- Prévia medida: 384 × 384 px.
- Ambiente: Campo digital com uma carta forte em um lado, interface de mão e slots.
- Dimensões propostas: 12×8u; slots 0,8×1,2; zona livre 2u.
- Objetos propostos: 1 criatura inicial; 10 slots; 2 mãos; 2 vidas
- Materiais (6 famílias propostas, não texturas reais): Tabuleiro temático; slot; verso; atlas carta; FX; HUD
- Fase: Confronto por regras de cartas ficcional e ações disponíveis; manter estado da fase claro.
- Regras: integradas à fase anterior.
- Teste: Testar histórico de ações, mudanças de vida e término.

### R8-YUGIOH-12 | Yu-Gi-Oh! Master Duel — Arena vulcânica

- [Página de referência](https://www.ldplayer.net/blog/yu-gi-oh-master-duel-links-review.html)
- Prévia medida: 384 × 384 px.
- Ambiente: Campo temático com vermelho/laranja, cartas na mesa e vida.
- Dimensões propostas: 12×8u; borda de cenário 1,5u; tabuleiro no plano y0.
- Objetos propostos: 2 campos; 10 slots; 3 cartas iniciais; 6 FX decorativos
- Materiais (7 famílias propostas, não texturas reais): Rocha vulcânica; magma emissivo; tabuleiro; slot; carta; verso; HUD
- Fase: Skin troca ambiente sem alterar regras ou área clicável.
- Regras: integradas à fase anterior.
- Teste: Testar tema A/B com estado e coordenadas idênticos.

### R8-SOULS-01 | Dark Souls III — Catedral de encontro

- [Página de referência](https://www.eneba.com/hub/games/medieval-rpg-games/)
- Prévia medida: 512 × 512 px.
- Ambiente: Câmara gótica alta com corredor, esculturas, altar e figura luminosa.
- Dimensões propostas: 40×24×18m; porta 3×6; piso 1m módulos; avatar 1,75m.
- Objetos propostos: 1 jogador; 1 criatura; 8 colunas; 12 bancos; 2 portas; 18 luzes
- Materiais (8 famílias propostas, não texturas reais): Pedra gótica; piso laje; metal; vitral; madeira; luz; tecido; FX
- Fase: Arena ficcional com transição de exploração a encontro e objetivo de superação.
- Regras: integradas à fase anterior.
- Teste: Testar câmera, portas, colisão e leitura de animação.

### R8-SOULS-03 | Dark Souls III — Figura monumental

- [Página de referência](https://tobinboyle.blogspot.com/2022/03/dark-souls-3-hud-icons-status-effect.html)
- Prévia medida: 512 × 512 px.
- Ambiente: Salão de pedra com figura maciça em fundo escuro e plataforma de entrada.
- Dimensões propostas: 32×24×22m; plataforma 10×8; figura 6m; colunas Ø1,1m.
- Objetos propostos: 1 jogador; 1 figura; 8 colunas; 4 luminárias; 2 entradas
- Materiais (7 famílias propostas, não texturas reais): Calcário; pedra desgastada; metal; tecido; piso; névoa; FX
- Fase: Encontro baseado em estados, sinalização de ações e ponto de retorno.
- Regras: integradas à fase anterior.
- Teste: Testar escalas e rota livre na arena.

### R8-SOULS-04 | Dark Souls III — Terraço e fortaleza

- [Página de referência](https://www.hd-tecnologia.com/review-dark-souls-iii/)
- Prévia medida: 512 × 512 px.
- Ambiente: Varanda quebrada com horizonte de telhados góticos e luz dourada.
- Dimensões propostas: 50×30m de terraço; parapeto 1m; fundo fortaleza 250m virtual.
- Objetos propostos: 1 jogador; 15 ruínas; 10 pilares; 1 zona de vista; 2 escadas
- Materiais (7 famílias propostas, não texturas reais): Pedra quebrada; argamassa; telha; céu; neblina; armadura; HUD
- Fase: Exploração e vista de landmark; carregamento progressivo.
- Regras: integradas à fase anterior.
- Teste: Testar LOD e limite de cenário.

### R8-SOULS-05 | Dark Souls III — Bacia de cera

- [Página de referência](https://www.fandomspot.com/ds3-sharp-gem-farming/)
- Prévia medida: 384 × 384 px.
- Ambiente: Catedral em ruínas, bacia grande, altar, piso rachado e luz quente.
- Dimensões propostas: 28×20×16m; bacia Ø5m; degrau 0,35; altar 6×2m.
- Objetos propostos: 1 jogador; 1 bacia; 6 pilares; 10 detritos; 10 velas
- Materiais (7 famílias propostas, não texturas reais): Pedra; piso rachado; cera estilizada; madeira; bronze; fogo; tecido
- Fase: Interação contextual com elemento de cena e retomada de exploração.
- Regras: integradas à fase anterior.
- Teste: Testar prompt, colisão circular e persistência.

### R8-SOULS-06 | Dark Souls III — Arena circular

- [Página de referência](https://www.fandomspot.com/ds3-farming-build/)
- Prévia medida: 512 × 512 px.
- Ambiente: Anel de pedra, paredes altíssimas, iluminação baixa e figura gigantesca.
- Dimensões propostas: Diâmetro 36m; altura 20m; borda 2m; pilares Ø1m.
- Objetos propostos: 1 avatar; 1 entidade; 12 pilares; 4 entradas; 12 luzes
- Materiais (7 famílias propostas, não texturas reais): Pedra; granito; metal; névoa; fogo; tecido; FX
- Fase: Arena redonda com limites e marcador de fase; resultado confiável.
- Regras: integradas à fase anterior.
- Teste: Testar câmera em borda e vazão de estados.

### R8-SOULS-07 | Dark Souls III — Câmara de tronos

- [Página de referência](https://www.gamewatcher.com/news/2016-12-04-pc-players-see-dark-souls-iii-bonfire-crash-quick-fix-already-discovered)
- Prévia medida: 512 × 512 px.
- Ambiente: Câmara com arco, plataforma elevada, trono e fileiras de velas.
- Dimensões propostas: 30×18×15m; plataforma 8×6m; elevação 1,2m.
- Objetos propostos: 1 jogador; 1 trono; 4 pilares; 10 escadas; 20 velas
- Materiais (7 famílias propostas, não texturas reais): Pedra escura; madeira; tecido; velas; chão; névoa; avatar
- Fase: Exploração narrativa com gatilho de objetivo na plataforma.
- Regras: integradas à fase anterior.
- Teste: Testar trigger único e iluminação.

### R8-SOULS-08 | Dark Souls III — Corredor de tapete

- [Página de referência](https://blog.game084.com/archives/47548670.html)
- Prévia medida: 384 × 384 px.
- Ambiente: Catedral com tapete vermelho, detritos, arcos altos e plataforma distante.
- Dimensões propostas: 42×20×18m; tapete 30×3; arcos 7m; passagens 4m.
- Objetos propostos: 1 jogador; 1 entidade; 8 arcos; 20 detritos; 2 portas
- Materiais (7 famílias propostas, não texturas reais): Pedra; tapete têxtil; entulho; vitral; iluminação; metal; UI
- Fase: Encontro após percurso; sinalização clara de início e fim.
- Regras: integradas à fase anterior.
- Teste: Testar área navegável, porta e reinício.

### R8-SOULS-10 | Dark Souls III — Ponte congelada

- [Página de referência](https://roguey.co.uk/forum/board-34/topic-1515/)
- Prévia medida: 512 × 512 px.
- Ambiente: Ponte de pedra fria perante castelo gótico distante, neve e céu lunado.
- Dimensões propostas: 60×8m; parapeto 1,2m; castelo 180m virtual; avatar 1,75m.
- Objetos propostos: 1 jogador; 12 módulos de ponte; 2 torres distantes; 8 partículas
- Materiais (8 famílias propostas, não texturas reais): Pedra; neve; gelo; céu; neblina; aço; tecido; HUD
- Fase: Travessia e checkpoint modular; fundo separado da navegação.
- Regras: integradas à fase anterior.
- Teste: Testar visibilidade, extremo e zona sem queda falsa.

### R8-SOULS-11 | Dark Souls III — Catedral com companheiros

- [Página de referência](https://www.gamerguides.com/dark-souls-iii/guide/walkthrough/the-lords-of-cinder/deacons-of-the-deep)
- Prévia medida: 384 × 384 px.
- Ambiente: Câmara fria com velas, várias figuras e efeitos translúcidos.
- Dimensões propostas: 36×26×18m; corredor 5m; avatar 1,75m.
- Objetos propostos: 1 jogador; 2 companheiros; 12 NPCs; 8 pilares; 20 velas
- Materiais (7 famílias propostas, não texturas reais): Pedra; madeira; cera; tecido; atlas NPCs; transparência; HUD
- Fase: IA de grupo fictício com espaço, prioridades e sem sobreposição rígida.
- Regras: integradas à fase anterior.
- Teste: Testar navmesh, separação e estado compartilhado.

### R8-SOULS-12 | Dark Souls III — Arena em cenário cinzento

- [Página de referência](https://www.gamerguides.com/dark-souls-iii/guide/walkthrough/kiln-of-the-first-flame/soul-of-cinder)
- Prévia medida: 384 × 384 px.
- Ambiente: Chão amplo em cinzas, céu escuro e figura única acompanhada de HUD.
- Dimensões propostas: 50×40m; elevação 0–2m; avatar 1,75m; entidade 3m.
- Objetos propostos: 1 avatar; 1 entidade; 12 ruínas; 20 partículas; 1 barra de fase
- Materiais (8 famílias propostas, não texturas reais): Cinza; rocha; metal; tecido; céu; névoa; efeito fogo; HUD
- Fase: Encontro multifase de jogo, estados visualmente diferenciados.
- Regras: integradas à fase anterior.
- Teste: Testar mudança de fase, evento de resultado único e replay.

### R8-AUTO-01 | Teamfight Tactics — Tabuleiro de fogo

- [Página de referência](https://www.buffed.de/Teamfight-Tactics-Spiel-68057/Specials/Hearthstone-Battlegrounds-1340432/)
- Prévia medida: 384 × 384 px.
- Ambiente: Grade hexagonal com unidades, painel de sinergias e eventos incandescentes.
- Dimensões propostas: Grade 7×4 por lado proposta; hex raio 0,55u; câmera 50°.
- Objetos propostos: 2 equipes ×6; 56 casas; 1 loja; 1 placar; 4 FX
- Materiais (6 famílias propostas, não texturas reais): Pedra; chão hex; magma emissivo; atlas unidades; ícones; HUD
- Fase: Preparação por posicionamento, resolução automática e recompensa.
- Regras: integradas à fase anterior.
- Teste: Testar célula ocupada, início único e mesma seed.

### R8-AUTO-02 | Teamfight Tactics — Plataforma florestal

- [Página de referência](https://www.malavida.com/br/soft/teamfight-tactics/)
- Prévia medida: 384 × 384 px.
- Ambiente: Tabuleiro suspenso sobre floresta, cinco agentes visíveis contra três.
- Dimensões propostas: 10×8u; hex raio 0,55; borda 1,5u.
- Objetos propostos: 5 aliados; 3 oponentes; 56 casas; 8 árvores; 1 loja
- Materiais (7 famílias propostas, não texturas reais): Relva; pedra; madeira; folhagem; sombra; unidades; HUD
- Fase: Sinergias calculem a composição; skin visual separada.
- Regras: integradas à fase anterior.
- Teste: Testar ativação/desativação de tags de composição.

### R8-AUTO-03 | Teamfight Tactics — Loja de personagens

- [Página de referência](https://www.xemgame.com/lmht-huong-dan-lam-nhiem-vu-dat-level-6-o-round-thu-11-trong-dau-truong-chan-ly-post295312.html)
- Prévia medida: 384 × 384 px.
- Ambiente: Formação no tabuleiro e cinco ofertas na barra inferior.
- Dimensões propostas: 10×8u; loja altura 220px; cartas 130×180px.
- Objetos propostos: 6 unidades; 5 ofertas; 8 espaços reserva; 56 casas; 1 HUD
- Materiais (7 famílias propostas, não texturas reais): Piso; slot; avatar; cartão; ícones; destaque; HUD
- Fase: Compra virtual e arraste a posição elegível, sem transação financeira.
- Regras: integradas à fase anterior.
- Teste: Testar saldo, inventário e refresh determinístico.

### R8-AUTO-04 | Teamfight Tactics — Combate com símbolos

- [Página de referência](https://www.invenglobal.com/articles/16474/tft-set-6-5-best-comps-augments)
- Prévia medida: 384 × 384 px.
- Ambiente: Unidades no tabuleiro com barras, emblemas e escudos coloridos.
- Dimensões propostas: 10×8u; hex 0,55; barra 70×8px no alvo.
- Objetos propostos: 12 agentes; 56 células; 12 barras; 6 FX; 1 HUD
- Materiais (7 famílias propostas, não texturas reais): Pedra; relva; unidades; aura; escudo; ícones; UI
- Fase: Agentes resolvem ações por ticks e sinergias, com captura de estado.
- Regras: integradas à fase anterior.
- Teste: Testar barras sincronizadas, ordem de efeitos e empate.

### R8-AUTO-05 | Teamfight Tactics — Painel econômico

- [Página de referência](https://alfabetajuega.com/guia/guia-completa-teamfight-tactics-consejos-tutoriales-composiciones/teamfight-tactics-enemigos-y-rondas-de-la-partida)
- Prévia medida: 384 × 384 px.
- Ambiente: Partida com XP, nível, moeda virtual e decisões de compra/atualização.
- Dimensões propostas: 10×8u; painel 350×230px; loja 5 espaços.
- Objetos propostos: 8 unidades; 5 ofertas; 1 moeda; 1 XP; 56 casas
- Materiais (6 famílias propostas, não texturas reais): Terreno; slot; atlas personagem; cartão; ícone moeda; UI
- Fase: Escolha de economia virtual e atualização de loja por seed.
- Regras: integradas à fase anterior.
- Teste: Testar limites de XP, moeda não negativa e custo.

### R8-AUTO-06 | Teamfight Tactics — Visita de tabuleiro

- [Página de referência](https://mobalytics.gg/blog/tft/3-tft-mechanics-that-need-updating/)
- Prévia medida: 384 × 384 px.
- Ambiente: Modo observação e grade com campeões; painel de sinergias.
- Dimensões propostas: 10×8u; 56 casas; área lateral 320px.
- Objetos propostos: 8 unidades; 1 perfil observador; 5 slots loja; 8 reserva
- Materiais (6 famílias propostas, não texturas reais): Terreno; unidade; moldura; ícones; fundo; HUD
- Fase: Visualizar somente dados permitidos de outro tabuleiro sem editar estado.
- Regras: integradas à fase anterior.
- Teste: Testar isolamento do observador.

### R8-AUTO-07 | Teamfight Tactics — Rodada avançada

- [Página de referência](https://alfabetajuega.com/guia/guia-completa-teamfight-tactics-consejos-tutoriales-composiciones/mejores-estrategias-para-llegar-al-top-1-en-tft)
- Prévia medida: 384 × 384 px.
- Ambiente: Equipe numerosa em confronto; HUD de nível e sinergia.
- Dimensões propostas: 10×8u; 56 casas; agentes Ø0,7u proposta.
- Objetos propostos: 16 agentes; 16 barras; 6 FX; 1 tempo; 1 placar
- Materiais (6 famílias propostas, não texturas reais): Tabuleiro; unidades; grama; sombra; FX; UI
- Fase: Simulação de rodada crescente, processamento em ticks.
- Regras: integradas à fase anterior.
- Teste: Testar 8×8 agentes e desempenho.

### R8-AUTO-08 | Teamfight Tactics — Tema cyber city

- [Página de referência](https://www.yardbarker.com/video_games/articles/teamfight_tactics_set_14_successfully_cease_and_desist_your_opponents_to_low_roll_jail/s1_17458_42060487)
- Prévia medida: 384 × 384 px.
- Ambiente: Plataforma suspensa temática com agentes, cores e placas de sinergia.
- Dimensões propostas: 10×8u; borda 1u; luzes emissivas; 56 casas.
- Objetos propostos: 12 agentes; 10 elementos cenário; 4 luzes; 1 loja
- Materiais (6 famílias propostas, não texturas reais): Metal; placa cyber; neon; grade; unidades; HUD
- Fase: Tema por materiais sem alterar alcance ou regras.
- Regras: integradas à fase anterior.
- Teste: Testar paridade de skins e visibilidade.

### R8-AUTO-09 | Teamfight Tactics — Composição mista

- [Página de referência](https://pt.ldplayer.net/blog/752.html)
- Prévia medida: 512 × 512 px.
- Ambiente: Campeões com emblemas variados na grid e progresso XP.
- Dimensões propostas: 10×8u; hex 0,55; slots reserva 0,8u.
- Objetos propostos: 10 agentes; 8 reserva; 56 casas; 5 ofertas; 1 legenda
- Materiais (6 famílias propostas, não texturas reais): Pedra; grama; slot; unidade; emblema; UI
- Fase: Ativar combinação de atributos por tabela declarativa.
- Regras: integradas à fase anterior.
- Teste: Testar conflito de 2 sinergias e atualização após troca.

### R8-AUTO-11 | Teamfight Tactics — Tabuleiro lava

- [Página de referência](https://www.republicworld.com/tech/gaming/tft-zed-build-stats-items-and-counters)
- Prévia medida: 384 × 384 px.
- Ambiente: Densidade de unidades em arena incandescente e loja inferior.
- Dimensões propostas: 10×8u; contorno lava 1,2u; hex 0,55.
- Objetos propostos: 16 agentes; 56 hexes; 8 reserva; 5 cartas; 6 FX
- Materiais (7 famílias propostas, não texturas reais): Basalto; lava emissiva; grade; unidade; FX; cartão; HUD
- Fase: Combate automático, skin e planejamento separados.
- Regras: integradas à fase anterior.
- Teste: Testar ordem determinista sob muitas entidades.

### R8-HACK-01 | Devil May Cry 5 — Praça urbana molhada

- [Página de referência](https://www.devilmaycry.com/5/us/about/)
- Prévia medida: 384 × 384 px.
- Ambiente: Pedra/rua com reflexos, letreiros e figuras em confronto, HUD expressivo.
- Dimensões propostas: 36×28×12m; via 10m; avatar 1,8m.
- Objetos propostos: 1 avatar; 4 criaturas; 6 fachadas; 3 letreiros; 8 luzes
- Materiais (8 famílias propostas, não texturas reais): Asfalto molhado; concreto; vidro; tijolo; neon; tecido; criaturas; partículas
- Fase: Arena de ação urbana ficcional com movimentos encadeáveis e índice de estilo.
- Regras: integradas à fase anterior.
- Teste: Testar fila de animações, feedback e câmera.

### R8-HACK-02 | Devil May Cry 5 — Praça invadida

- [Página de referência](https://www.gamewatcher.com/reviews/devil-may-cry-5-review/13104)
- Prévia medida: 384 × 384 px.
- Ambiente: Área urbana em ruínas com formas vegetais escuras e criaturas fantásticas.
- Dimensões propostas: 40×30m; blocos 6×8×12m; raízes Ø0,8–2m.
- Objetos propostos: 1 avatar; 3 companheiros; 4 criaturas; 12 raízes; 18 detritos
- Materiais (7 famílias propostas, não texturas reais): Pedra; asfalto; alvenaria; atlas forma orgânica; tecido; aura; FX
- Fase: Controle de personagem e companheiros virtuais por estados de ação.
- Regras: integradas à fase anterior.
- Teste: Testar troca de controle e persistência de companheiros.

### R8-HACK-03 | Devil May Cry 5 — Efeito aéreo

- [Página de referência](https://www.famitsu.com/news/201903/08172830.html)
- Prévia medida: 512 × 512 px.
- Ambiente: Figuras em ambiente escuro, efeito laranja amplo e partículas de movimento.
- Dimensões propostas: 25×22×12m; faixa de salto 0–5m; piso modular 1m.
- Objetos propostos: 1 avatar; 2 criaturas; 4 plataformas; 6 FX
- Materiais (6 famílias propostas, não texturas reais): Concreto; pedra; fundo sombra; tecido; criatura; FX laranja
- Fase: Ação em solo/ar com transições de movimento legíveis.
- Regras: integradas à fase anterior.
- Teste: Testar estados airborne, aterrissagem e efeitos.

### R8-HACK-04 | Devil May Cry 5 — Rua noturna

- [Página de referência](https://www.toshigame.site/entry/2019/03/07/001320/222/)
- Prévia medida: 384 × 384 px.
- Ambiente: Rua molhada, semáforos, letreiro e edifícios degradados; duas figuras.
- Dimensões propostas: 45×18m; calçada 2m; semáforo 3m; fachada 8–16m.
- Objetos propostos: 1 avatar; 2 criaturas; 8 fachadas; 3 postes; 4 letreiros
- Materiais (8 famílias propostas, não texturas reais): Asfalto; reflexo; calçada; tijolo; vidro; neon; personagem; UI
- Fase: Encontro na rua com delimitação de arena e feedback de ação.
- Regras: integradas à fase anterior.
- Teste: Testar limites, luz e leitura visual.

### R8-HACK-05 | Devil May Cry 5 — Praça de ruínas

- [Página de referência](https://gamerch.com/dmc5/64915)
- Prévia medida: 512 × 512 px.
- Ambiente: Área ampla com entulho, edifícios destruídos e entidade de grande escala.
- Dimensões propostas: 48×38m; criatura 6m; detrito 0,5–2m.
- Objetos propostos: 1 avatar; 1 criatura; 20 detritos; 8 ruínas; 2 saídas
- Materiais (7 famílias propostas, não texturas reais): Pedra quebrada; ferro; vidro; asfalto; fumaça; criatura; personagem
- Fase: Arena de entidade monumental por fases e pontos de retorno.
- Regras: integradas à fase anterior.
- Teste: Testar escala/câmera e estado de conclusão.

### R8-HACK-06 | Devil May Cry 5 — Cruzamento iluminado

- [Página de referência](https://vietgiaitri.com/top-10-tua-game-co-giao-dien-dep-me-ly-dua-nguoi-choi-den-the-gioi-day-dieu-ky-20220508i6436555/)
- Prévia medida: 512 × 512 px.
- Ambiente: Cruzamento sob chuva, sinal vermelho, reflexos e várias figuras.
- Dimensões propostas: 30×30m; via 10m; passeios 2m; fachadas 10m.
- Objetos propostos: 1 avatar; 3 criaturas; 4 postes; 6 fachadas; 8 reflexos
- Materiais (7 famílias propostas, não texturas reais): Asfalto molhado; concreto; vidro; tijolo; emissivo; figura; FX
- Fase: Ação rápida com leitura de movimento e HUD.
- Regras: integradas à fase anterior.
- Teste: Testar legibilidade sem flashes e queda de FPS.

### R8-HACK-08 | Devil May Cry 5 — Salão com estruturas

- [Página de referência](https://techraptor.net/gaming/reviews/devil-may-cry-5-review-devil-trigger-crybaby)
- Prévia medida: 512 × 512 px.
- Ambiente: Teto alto e interior devastado, estantes/debris e criatura de grande volume.
- Dimensões propostas: 42×24×16m; estante 2×0,5×3m; passagens 4m.
- Objetos propostos: 1 avatar; 1 criatura; 12 estantes; 20 detritos; 8 pilares
- Materiais (8 famílias propostas, não texturas reais): Madeira; pedra; papel; metal; tecido; criatura; névoa; FX
- Fase: Arena interior com oclusão ajustada e variações de fase.
- Regras: integradas à fase anterior.
- Teste: Testar câmera ao redor de pilares.

### R8-HACK-09 | Devil May Cry 5 — Voo sobre rua

- [Página de referência](https://www.tomsguide.com/us/devil-may-cry-5%2Creview-6248.html)
- Prévia medida: 512 × 512 px.
- Ambiente: Personagem em movimento acima de rua partida e figura alada.
- Dimensões propostas: 34×22×12m; altura de ação até 5m; rua 8m.
- Objetos propostos: 1 avatar; 2 criaturas; 6 fachadas; 8 entulhos; 4 FX
- Materiais (7 famílias propostas, não texturas reais): Asfalto; concreto; ruína; tecido; criatura; partículas; UI
- Fase: Transição solo/ar e sequência de ações por janelas.
- Regras: integradas à fase anterior.
- Teste: Testar pouso e não repetir evento.

### R8-HACK-10 | Devil May Cry 5 — Rua de fachada molhada

- [Página de referência](https://techraptor.net/gaming/reviews/devil-may-cry-5-review-devil-trigger-crybaby)
- Prévia medida: 512 × 512 px.
- Ambiente: Confronto entre figura central e entidade, piso refletivo e HUD de estilo.
- Dimensões propostas: 32×20m; via 10m; fachadas 6×8m.
- Objetos propostos: 1 avatar; 1 criatura; 6 fachadas; 10 detritos; 4 FX
- Materiais (7 famílias propostas, não texturas reais): Asfalto; vidro; concreto; reboco; tecido; entidade; HUD
- Fase: Ações ficcionais e índice de estilo pela variedade de eventos.
- Regras: integradas à fase anterior.
- Teste: Testar limites do índice e ausência de duplicação.

### R8-HACK-11 | Devil May Cry 5 — Telhado industrial

- [Página de referência](https://www.gamestar.de/galerien/devil_may_cry_5%2C133688.html)
- Prévia medida: 512 × 512 px.
- Ambiente: Contêineres, tijolo, céu nublado e ação aérea acima de cenário industrial.
- Dimensões propostas: 34×24×10m; contêiner 6×2,4×2,6m; borda 1m.
- Objetos propostos: 1 avatar; 4 criaturas; 5 contêineres; 8 dutos; 4 bordas
- Materiais (7 famílias propostas, não texturas reais): Chapa pintada; ferrugem; tijolo; concreto; céu; tecido; FX
- Fase: Ação aérea no telhado, limite visível e chão seguro.
- Regras: integradas à fase anterior.
- Teste: Testar colisão, rotas e limite da câmera.

### R8-BULLET-01 | Touhou 15: Legacy of Lunatic Kingdom — Espiral rosa

- [Página de referência](https://wlistdb.com/en/games/game/touhou-kanjuden-legacy-of-lunatic-kingdom)
- Prévia medida: 384 × 384 px.
- Ambiente: Céu escuro, sequência espiral e personagem na parte inferior; painel vertical de pontuação.
- Dimensões propostas: Arena lógica 384×448u; painel 256×480u; projétil Ø8u; avatar 24u.
- Objetos propostos: 1 avatar; 1 emissor; 120 projéteis ativos máx.; 1 placar
- Materiais (6 famílias propostas, não texturas reais): Céu azul; nuvens opacas; sprite rosa; aura branca; moldura floral; fonte bitmap
- Fase: Espiras decorativas se tornam obstáculos virtuais; proximidade sem contato soma graze.
- Regras: integradas à fase anterior.
- Teste: Validar colisão por hitbox interna e contador de contatos próximos.

### R8-BULLET-02 | Touhou 15: Legacy of Lunatic Kingdom — Estrelas e feixes

- [Página de referência](https://toukouproject.blog.fc2.com/blog-entry-49.html)
- Prévia medida: 384 × 384 px.
- Ambiente: Feixes vermelhos em leque e estrelas azuis sobre campo escuro, tempo visível.
- Dimensões propostas: 384×448u; estrelas Ø10u; linhas visuais 12u; margem HUD 16u.
- Objetos propostos: 1 chefe; 8 linhas; 90 estrelas; 1 contador
- Materiais (6 famílias propostas, não texturas reais): Fundo noturno; brilho vermelho; núcleo branco; estrela azul; moldura dourada; números
- Fase: Etapa cronometrada de padrões alternados; efeitos não confundem área simulada.
- Regras: integradas à fase anterior.
- Teste: Testar contraste, pausa e sincronismo entre efeito e colisão.

### R8-BULLET-03 | Touhou 15: Legacy of Lunatic Kingdom — Extra azul

- [Página de referência](https://ameblo.jp/scarecrow-xx/entry-12871727423.html)
- Prévia medida: 256 × 256 px.
- Ambiente: Grupos azuis curvos convergem no plano com moldura rosada, barra de estado à direita.
- Dimensões propostas: 384×448u; trajetórias curvas R40–160u; avatar 24×24u.
- Objetos propostos: 1 chefe; 10 emissores virtuais; 180 sprites; 1 HUD
- Materiais (5 famílias propostas, não texturas reais): Roxo profundo; ponto azul; brilho ciano; estrela branca; dourado ornamental
- Fase: Fase extra requer controle contínuo; pontuação, energia e vidas independentes.
- Regras: integradas à fase anterior.
- Teste: Verificar limite de sprites e retomada de checkpoint.

### R8-BULLET-04 | Touhou 15: Legacy of Lunatic Kingdom — Círculo sobre floresta

- [Página de referência](https://backloggd.com/games/touhou-kanjuden-legacy-of-lunatic-kingdom/)
- Prévia medida: 384 × 384 px.
- Ambiente: Círculo púrpura superior, anel azul-claro, fundo verde com profundidade.
- Dimensões propostas: 384×448u; anel R80u; fundo 384×896u repetível.
- Objetos propostos: 1 chefe; 1 círculo gráfico; 80 pontos; 3 planos de fundo
- Materiais (5 famílias propostas, não texturas reais): Mata escura; neblina; roxo emissivo; azul pálido; moldura
- Fase: UI separada do plano lógico; fundo rola sem alterar hitbox.
- Regras: integradas à fase anterior.
- Teste: Testar três velocidades do fundo sem modificar dificuldade.

### R8-BULLET-05 | Touhou 15: Legacy of Lunatic Kingdom — Espiral carmim

- [Página de referência](https://www.reddit.com/r/touhou/comments/3gxj0f/unofficial_lolk_spoiler_thread_enter_at_your_own/)
- Prévia medida: 384 × 384 px.
- Ambiente: Projéteis rubros numerosos percorrem curvas ao redor de efeito central; painel de pontuação.
- Dimensões propostas: 384×448u; sprites Ø6–12u; R20–180u.
- Objetos propostos: 1 chefe; 180 pontos; 4 emissores; 1 painel
- Materiais (5 famílias propostas, não texturas reais): Gradiente violeta; brilho rubi; contorno branco; flor ornamental; fonte
- Fase: Etapa de repetição angular com variação por tempo virtual; graze controlado.
- Regras: integradas à fase anterior.
- Teste: Testar cancelamento dos sprites ao reinício e contagem independente.

### R8-BULLET-06 | Touhou 15: Legacy of Lunatic Kingdom — Faixas horizontais

- [Página de referência](https://toukouproject.blog.fc2.com/blog-entry-49.html)
- Prévia medida: 384 × 384 px.
- Ambiente: Feixes horizontais avermelhados e pontos verdes; chefe no alto da tela.
- Dimensões propostas: 384×448u; faixa 384×12u; ponto Ø8u.
- Objetos propostos: 1 chefe; 6 faixas; 100 pontos; 1 temporizador
- Materiais (5 famílias propostas, não texturas reais): Fundo preto; verde emissivo; feixe coral; branco central; moldura
- Fase: Faixas aparecem com aviso visual; mudança de fase limpa obstáculos anteriores.
- Regras: integradas à fase anterior.
- Teste: Validar aviso acessível e limpeza no limite de tempo.

### R8-BULLET-07 | Touhou 15: Legacy of Lunatic Kingdom — Círculos de sonho

- [Página de referência](https://eientei.boards.net/thread/479/touhou-legacy-lunatic-kingdom-discussion?page=2)
- Prévia medida: 384 × 384 px.
- Ambiente: Padrão radial multicolorido com efeito central e moldura estática.
- Dimensões propostas: 384×448u; círculos R30–170u; sprites Ø8u.
- Objetos propostos: 1 chefe; 8 raios; 96 pontos; 1 painel
- Materiais (5 famílias propostas, não texturas reais): Fundo nebuloso; amarelo; magenta; ciano; ornamento
- Fase: Etapa de chefe organizada em estados; anéis mudam ao vencer fase.
- Regras: integradas à fase anterior.
- Teste: Testar transição atômica e ausência de duplicação de score.

### R8-BULLET-08 | Touhou 15: Legacy of Lunatic Kingdom — Estrelas lunares

- [Página de referência](https://www.crescent-closet.com/entry/2015/08/30/%E6%9D%B1%E6%96%B9%E7%B4%BA%E7%8F%A0%E4%BC%9D_%E5%AE%8C%E5%85%A8%E7%84%A1%E6%AC%A0%E3%83%8E%E3%83%BC%E3%83%9E%E3%83%AB%E3%82%AF%E3%83%AA%E3%82%A2%E3%81%BE%E3%81%A7%E3%81%AE%E6%84%9F%E6%83%B3)
- Prévia medida: 384 × 384 px.
- Ambiente: Superfície lunar ao fundo, estrelas azuis em trajetórias curvas e avatar verde.
- Dimensões propostas: 384×448u; estrela 10×10u; fundo 384×896u.
- Objetos propostos: 3 planos; 100 estrelas; 1 avatar; 1 contador
- Materiais (5 famílias propostas, não texturas reais): Regolito cinza; horizonte escuro; estrela azul; brilho branco; UI
- Fase: Sistema de cenário decorativo separado da lógica; estrelas variam em posição.
- Regras: integradas à fase anterior.
- Teste: Testar legibilidade em fundo claro e escuro.

### R8-BULLET-10 | Touhou 15: Legacy of Lunatic Kingdom — Anéis magenta

- [Página de referência](https://www.reddit.com/r/touhou/comments/3h4x0e/touhou_15_legacy_of_lunatic_kingdom/)
- Prévia medida: 384 × 384 px.
- Ambiente: Anéis concêntricos magenta em expansão e contador de bônus.
- Dimensões propostas: 384×448u; R30–190u; pontos Ø8u; contador 100×20u.
- Objetos propostos: 1 chefe; 8 anéis; 160 pontos; 1 timer
- Materiais (5 famílias propostas, não texturas reais): Fundo escuro; pink emissivo; violeta; fonte clara; moldura
- Fase: Final de fase virtual, bônus condicionado a conclusão e tempo.
- Regras: integradas à fase anterior.
- Teste: Testar fim por conclusão, fim por tempo e reinício.

### R8-BULLET-11 | Touhou 15: Legacy of Lunatic Kingdom — Pentagrama e água

- [Página de referência](https://note.com/kst_shirakashi/n/n9151134d30f0)
- Prévia medida: 384 × 384 px.
- Ambiente: Efeito pentagrama vermelho na região central-superior e formas aqua descendentes.
- Dimensões propostas: 384×448u; símbolo 96u; sprites 8×14u.
- Objetos propostos: 1 efeito; 1 chefe; 80 pontos; 1 trilha visual
- Materiais (5 famílias propostas, não texturas reais): Preto; glifo vermelho; azul-turquesa; brilho branco; borda
- Fase: Forma decorativa não é colisão; projéteis individuais definidos por sprites.
- Regras: integradas à fase anterior.
- Teste: Testar correspondência de cada hitbox e visibilidade de avatar.

### R8-VISUAL-01 | Phoenix Wright: Ace Attorney Trilogy — Contestação de áudio

- [Página de referência](https://minireview.io/adventure/ace-attorney-trilogy)
- Prévia medida: 512 × 512 px.
- Ambiente: Tribunal de madeira com personagem em terno azul, gesto e caixa de texto.
- Dimensões propostas: Sala proposta 12×8×4m; balcão 3×0,65×1,15m; textbox 1280×170px.
- Objetos propostos: 1 personagem; 1 bancada; 2 painéis; 1 caixa texto
- Materiais (5 famílias propostas, não texturas reais): Madeira envernizada; moldura dourada; tecido azul; gravata vermelha; fundo de texto
- Fase: Diálogo ramificado por seleção de evidência abstrata; narrativa avança em estados.
- Regras: integradas à fase anterior.
- Teste: Testar evidência correta e incorreta sem quebrar sequência.

### R8-VISUAL-02 | Phoenix Wright: Ace Attorney Trilogy — Decisão diante do juiz

- [Página de referência](https://www.gameblast.com.br/2019/05/analise-phoenix-wright-ace-attorney-trilogy-mistura-comedia-seriedade.html)
- Prévia medida: 512 × 512 px.
- Ambiente: Personagem frontal, tribunal ao fundo e duas alternativas sobrepostas.
- Dimensões propostas: Sala 12×8×4m; bancada 3×0,8m; opções 360×62px.
- Objetos propostos: 1 personagem; 1 banca; 2 botões; 1 caixa
- Materiais (5 famílias propostas, não texturas reais): Madeira castanha; teto creme; tecido azul; retângulo branco; sombra
- Fase: Escolha registrada altera flags e resposta; pode voltar ao texto quando previsto.
- Regras: integradas à fase anterior.
- Teste: Testar seleção com mouse, toque e teclado.

### R8-VISUAL-03 | Phoenix Wright: Ace Attorney Trilogy — Painel de provas

- [Página de referência](https://www.avaarnettux.com/post/comparing-aces-ace-attorney-ui-across-the-series)
- Prévia medida: 384 × 384 px.
- Ambiente: Foto de subsolo emoldurada, ícones de prova em fila e caixa narrativa.
- Dimensões propostas: Painel 900×520px; foto 540×320px; ícones 72px.
- Objetos propostos: 1 foto; 8 slots; 1 cursor; 1 caixa de texto
- Materiais (5 famílias propostas, não texturas reais): Tijolo escuro da foto; papel; ícones vetoriais; contorno cinza; vidro
- Fase: UI permite comparar prova virtual e fala; não alterar arte em navegação.
- Regras: integradas à fase anterior.
- Teste: Testar foco, retorno e persistência da evidência consultada.

### R8-VISUAL-04 | Phoenix Wright: Ace Attorney Trilogy — Cena com mentora

- [Página de referência](https://www.retrogamestrove.com/game/phoenix-wright-ace-attorney-trilogy/)
- Prévia medida: 512 × 512 px.
- Ambiente: Personagem em primeiro plano inclinada sobre bancada e madeira esculpida atrás.
- Dimensões propostas: Ambiente 12×8×4m; personagem 1,7m; moldura 3×2m.
- Objetos propostos: 1 sprite; 1 bancada; 3 painéis; 1 janela de diálogo
- Materiais (5 famílias propostas, não texturas reais): Painel madeira; dourado; tecido escuro; pele ilustrada; texto preto
- Fase: Sequência narrativa apresenta pressão e muda expressão em passos definidos.
- Regras: integradas à fase anterior.
- Teste: Testar troca de pose sem deslocar fundo ou caixa.

### R8-VISUAL-05 | Phoenix Wright: Ace Attorney Trilogy — Promotor com documento

- [Página de referência](https://www.mobygames.com/game/69940/phoenix-wright-ace-attorney-trilogy/screenshots/switch/995373/)
- Prévia medida: 512 × 512 px.
- Ambiente: Personagem junto ao púlpito ergue folha diante da sala ornamentada.
- Dimensões propostas: Banca 3×0,8×1,15m; folha 0,21×0,29m; sprite 400×600px.
- Objetos propostos: 1 personagem; 1 folha; 1 bancada; 1 painel
- Materiais (5 famílias propostas, não texturas reais): Folha branca; veludo vinho; madeira; parede dourada; texto
- Fase: Evento de diálogo adiciona evidência ao inventário abstrato.
- Regras: integradas à fase anterior.
- Teste: Testar aparecimento da nova prova uma única vez.

### R8-VISUAL-06 | Phoenix Wright: Ace Attorney Trilogy — Portão do estúdio

- [Página de referência](https://mob.org/en/android/games/g-ace-attorney-trilogy)
- Prévia medida: 512 × 512 px.
- Ambiente: Pátio externo, grade, placa Studio 1, câmera cenográfica e personagem de casaco verde.
- Dimensões propostas: Pátio 18×8m; portão 4×2,8m; faixa 1,5m.
- Objetos propostos: 1 portão; 1 placa; 1 câmera cenográfica; 1 sprite; 1 caixa
- Materiais (5 famílias propostas, não texturas reais): Aço pintado; concreto; tijolo; casaco verde; placa branca
- Fase: Modo investigação alterna diálogo, examinar pontos e inventário.
- Regras: integradas à fase anterior.
- Teste: Testar tabulação de pontos interativos sem movimentação 3D real.

### R8-VISUAL-07 | Phoenix Wright: Ace Attorney Trilogy — Testemunha de chapéu

- [Página de referência](https://thinkygames.com/games/phoenix-wright-ace-attorney-trilogy/)
- Prévia medida: 384 × 384 px.
- Ambiente: Personagem com chapéu em frente à bancada, arquitetura clara ornamentada.
- Dimensões propostas: Sala 12×8×4m; sprite 1,78m; bancada 3m.
- Objetos propostos: 1 personagem; 1 bancada; 4 molduras; 1 caixa
- Materiais (5 famílias propostas, não texturas reais): Madeira marrom; ornamento dourado; tecido vermelho; chapéu couro ilustrado; fundo
- Fase: Depoimento segmentado por frase; escolha de pressionar ou prosseguir.
- Regras: integradas à fase anterior.
- Teste: Testar navegação para trás sem repetir recompensa.

### R8-VISUAL-08 | Phoenix Wright: Ace Attorney Trilogy — Três respostas

- [Página de referência](https://www.gamewatcher.com/reviews/phoenix-wright-ace-attorney-trilogy-review/13111)
- Prévia medida: 512 × 512 px.
- Ambiente: Personagem frontal ao fundo, três opções de fala e caixa interativa.
- Dimensões propostas: 1280×720px; lista 720×210px; três botões 48px alt.
- Objetos propostos: 1 personagem; 3 botões; 1 indicador; 1 fundo
- Materiais (5 famílias propostas, não texturas reais): Tecido vinho; madeira; papel da opção; destaque amarelo; sombra
- Fase: UI modal bloqueia avanço até decisão; registra ramo consistente.
- Regras: integradas à fase anterior.
- Teste: Testar cancelamento quando permitido e salvamento da opção.

### R8-VISUAL-09 | Phoenix Wright: Ace Attorney Trilogy — Documento em debate

- [Página de referência](https://www.gamepressure.com/editorials/8-visual-novel-games-with-best-stories/phoenix-wright-ace-attorney-trilogy/z95bb)
- Prévia medida: 512 × 512 px.
- Ambiente: Folha exibida diante do advogado; tribunal em perspectiva e texto de evidência.
- Dimensões propostas: Painel 1280×720px; documento 260×340px; caixa 1200×150px.
- Objetos propostos: 1 personagem; 1 prova; 1 fundo; 1 caixa
- Materiais (5 famílias propostas, não texturas reais): Documento claro; madeira; tecido azul; sombra; tipografia
- Fase: Apresentação da prova segue diálogo e permite comparar atributos da história.
- Regras: integradas à fase anterior.
- Teste: Testar mudança de idioma sem cortar parágrafo.

### R8-VISUAL-12 | Phoenix Wright: Ace Attorney Trilogy — Promotora na bancada

- [Página de referência](https://www.play-asia.com/phoenix-wright-ace-attorney-trilogy-english/13/70fonv)
- Prévia medida: 512 × 512 px.
- Ambiente: Personagem central atrás de balcão ornamentado; caixa narrativa baixa.
- Dimensões propostas: Sala 12×8×4m; bancada 3×0,8m; sprite 420×600px.
- Objetos propostos: 1 sprite; 1 banco; 1 ornamentação; 1 caixa
- Materiais (5 famílias propostas, não texturas reais): Madeira escura; branco do traje; tecido preto; dourado; fundo
- Fase: UI sincroniza expressão, pose, texto e efeito de ênfase sem alterar regras.
- Regras: integradas à fase anterior.
- Teste: Testar modo sem flashes e indicação acessível de fala.

### R8-STEALTH-01 | Hitman World of Assassination — Praça da fonte

- [Página de referência](https://gamingtrend.com/reviews/hitman-world-of-assassination-review-a-killer-conclusion/)
- Prévia medida: 384 × 384 px.
- Ambiente: Praça moderna com fonte de escultura, palmeiras, bancos e fachadas envidraçadas.
- Dimensões propostas: Praça proposta 40×30m; fonte Ø6m; banco 1,8m; edifício 16m.
- Objetos propostos: 1 fonte; 8 bancos; 6 palmeiras; 4 canteiros; 3 fachadas
- Materiais (6 famílias propostas, não texturas reais): Concreto claro; água; escultura polida; vidro azul; folhas; metal pintado
- Fase: Em simulação fictícia NPCs seguem rotinas; ambiente suporta interação narrativa sem instrução real.
- Regras: integradas à fase anterior.
- Teste: Testar navegação de NPCs, acessibilidade e colisão da fonte.

### R8-STEALTH-02 | Hitman World of Assassination — Balcão mediterrâneo

- [Página de referência](https://jj-labo.seesaa.net/article/HITMAN_World_of_Assassination_Episode_Sapienza.html)
- Prévia medida: 512 × 512 px.
- Ambiente: Balcão com grade, litoral azul, casas e farol distante.
- Dimensões propostas: Terraço 9×5m; grade 1,1m; cenário costeiro 200×200m.
- Objetos propostos: 1 balcão; 12 segmentos grade; 6 casas; 10 barcos decorativos; 1 farol
- Materiais (6 famílias propostas, não texturas reais): Ferro preto; pedra bege; água azul; reboco; telhas; céu
- Fase: Ambiente narrativo explorável, horizonte usa LOD; interação fictícia por pontos.
- Regras: integradas à fase anterior.
- Teste: Testar transição interior/exterior e limite de grade.

### R8-STEALTH-03 | Hitman World of Assassination — Rua de neon

- [Página de referência](https://kotaku.com/hitman-woa-freelancer-world-of-assassination-roguelike-2000620985)
- Prévia medida: 512 × 512 px.
- Ambiente: Beco molhado à noite, letreiros, reflexos e personagem.
- Dimensões propostas: Via 32×5m; fachadas 6m; placas 1,5×0,8m.
- Objetos propostos: 12 letreiros; 6 fachadas; 4 poças; 3 luminárias; 1 personagem
- Materiais (6 famílias propostas, não texturas reais): Asfalto úmido; vidro; metal oxidado; ciano emissivo; magenta; concreto
- Fase: Clima, iluminação e ruído decorativo tornam o cenário legível; estado ficcional de missão.
- Regras: integradas à fase anterior.
- Teste: Testar reflexos, contraste de HUD e chuva desativável.

### R8-STEALTH-04 | Hitman World of Assassination — Lobby dourado

- [Página de referência](https://www.controller-warriors.de/reviews/hitman-world-of-assassination/)
- Prévia medida: 512 × 512 px.
- Ambiente: Saguão alto com colunas, janelas, pavimento claro e multidão em trajes de festa.
- Dimensões propostas: 28×20×12m; colunas Ø1,2m; portas 3×5m.
- Objetos propostos: 8 colunas; 30 NPCs; 4 janelas; 3 balcões; 1 escadaria
- Materiais (6 famílias propostas, não texturas reais): Pedra polida; dourado; vidro; tecido; teto branco; tapete
- Fase: NPCs têm rotinas predefinidas e animação social; zonas virtuais somente como estados.
- Regras: integradas à fase anterior.
- Teste: Testar passagem de multidão e troca de animações.
