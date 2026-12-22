# 14 — nerael-jogo-esferas · Modo Queda v4 e v5 + tela inicial leve

Data: 22/12/2026 · Repositório: https://github.com/douglascorreacavasso/nerael-jogo-esferas · Commit: 4bc33fc (local, aguardando push)

## Problema relatado
- Quanto mais cores o jogador descobre na mesa, mais cores diferentes caem no Modo Queda, e as junções ficam impossíveis ("pote travado").
- Tela inicial travando (iframe com muitas animações).
- O irmão testou no site e não viu os botões novos: o site (GitHub Pages) só mostra o que foi para o GitHub; site e APK usam o mesmo código (`js/telas_extra.js`).

## Modo Queda v4 — anti-pote travado
| Ideia | Como ficou |
|---|---|
| Paleta da partida | Começa com 3 cores (primárias se o jogador tiver) e ganha +1 em 1.500 / 4.000 / 8.000 / 14.000 / 22.000 pts (máx. 8). |
| Queda inteligente | Peso maior para cores expostas no topo; após 4 quedas sem junção, a próxima é garantida de juntar. |
| Mistura no pote | Duas cores diferentes se fundem só se a receita do catálogo existir e o resultado estiver na paleta ou no pote (regra exata, sem arredondar). |
| Fases | 5k / 12k / 22k / 36k / 55k pts: esferas encolhem 12% e o céu muda de cor. |
| Eventos cósmicos | A cada 38–55 s: buraco negro, gravidade invertida, lua, maré, chuva de iguais, pote expande. |
| Colapso | Transbordou: 10 s para limpar, pontos ×2; sobreviveu = +1.000 e prêmio. Morte só se transbordar de novo em < 25 s. |
| Bomba de cor | A partir de 3.000 pts (4,5%): estoura todas da mesma cor. |
| Dica / Guardar / Segunda chance | Botões na lateral direita; partida só é gravada no fim real. |
| Combo | 5 / 8 / 12 junções dão carga de poder; multiplicador de pontos limitado a ×3. |

## Modo Queda v5 — esferas especiais (só no Modo Queda)
| Especial | Quando | O que faz |
|---|---|---|
| ★ Coringa | 6 quedas sem junção (50%), combo ×8, prêmio do colapso, 3% a partir de 800 pts | Vira cópia da primeira esfera que tocar e já evolui com ela. A mesa principal continua sem coringa. |
| Camaleão | 4% a partir de 800 pts | Troca de cor enquanto cai; trava no 1º toque ou ao chegar no fundo. |
| Pincel | 3% a partir de 2.000 pts | Pinta até 4 vizinhas do mesmo nível com a cor dele; as iguais se juntam. |

## Tela inicial leve
Vídeo pré-renderizado (`telas/inicio/inicio_loop.mp4`, 12 s) + imagens webp no lugar do iframe. Medido em emulação: abria em 16,0 s a 23 fps → 3,3 s a 60 fps.

## Testes (Chrome emulando Android e PC 1366×768; sem aparelho real)
- Robô simples, 16 cores descobertas: v3 perdeu em 33 s e 41 s; v4 durou 107 s e 118 s; v5 durou 111 s e 79 s.
- Pote lotado (90 esferas, CPU ÷4): 57–60 fps. Coringa, camaleão e pincel verificados; sem erros de JS.
- No PC (site): Dica, Guardar e os 3 poderes visíveis.

## Pendente
- Push do commit 4bc33fc (o site e o APK só atualizam depois dele).
- Homologação no celular real e calibragem de pontos/chances.
