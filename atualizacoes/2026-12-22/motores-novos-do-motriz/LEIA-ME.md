# Motores novos do MOTRIZ 0.4.0

22/12/2026. São 20 motores, todos aprovados nas 6 provas do MOTRIZ. Cada um tem ficha em `fichas/` e o documento Word sai pelo próprio MOTRIZ, no botão de gerar documento.

## 12 Frankensteins

Montados com pedaços do código que já existia nos programas.

| Motor | O que faz | Serve para |
|---|---|---|
| [VEREDITO](fichas/VEREDITO.md) | Recebe vários testes de uma vez e diz quais passam do acaso, já descontando quantos testes foram olhados. Diz também quantas tentativas faltam pra poder concluir. | MRC, MRCF, Marketron, Tarô, VA |
| [KAIRÓS](fichas/KAIRÓS.md) | Acha período e mudança de regime numa série e compara com a mesma série embaralhada. Se o embaralhado também acha, responde que não tem. | ASTRAL, App da Mega, VA, Bolsa |
| [ESFINGE](fichas/ESFINGE.md) | Ajusta várias fórmulas concorrentes aos dados e escolhe o próximo ponto a testar: aquele onde elas mais discordam. | CAIN, MRC, MOTRIZ |
| [LOGOS](fichas/LOGOS.md) | Confere se um texto reescrito manteve os fatos do original: preço, contato e horário. Mede também quanto do vocabulário mudou. | Criador de Conteúdo, CCS, BIM, Marketron |
| [ARIADNE](fichas/ARIADNE.md) | Pega uma peça pronta e volta até todas as fontes, apontando qual está sem licença ou com endereço ruim. | Atalaia, Pesquisador, Marketron |
| [GARIMPO](fichas/GARIMPO.md) | Lê o HTML de uma página, separa os vídeos, tira os endereços perigosos e ordena pelo que tem a ver com o alvo. | Pesquisador, BAIXAR VIDEOS, Lente |
| [APRENDIZ](fichas/APRENDIZ.md) | Vê exemplos de antes e depois, descobre o que cada ação exige e muda, e monta sozinho o passo a passo pra um objetivo novo. | RIP, Artezão, ORIGAMI, ROBOFICINA |
| [MÉTIS](fichas/MÉTIS.md) | Faz o plano, executa em simulação, percebe a falha no meio, bloqueia o que quebrou e replaneja de onde parou. | BIM, RIP Studio, ROBOFICINA |
| [PROTEU](fichas/PROTEU.md) | Aprende uma habilidade por demonstração num programa e reescreve pro outro, trocando peças e nome das ações. Se faltar tradução, recusa. | Artezão, ORIGAMI, ROBOFICINA, XODÓ |
| [QUIMERA](fichas/QUIMERA.md) | Simula o braço levando a carga, calcula quanto a garra e o motor gastam por viagem e compara com o que foi medido de verdade. | ROBOFICINA, Mesa 3D |
| [MÉTRON](fichas/MÉTRON.md) | Transforma número, texto ou grafo na mesma ficha de medidas, pra o MRC e o MRCF lerem tudo igual. Foto, som e 3D ainda não. | MRC, MRCF, Fábrica de Regras |
| [JANUS](fichas/JANUS.md) | Compara a lista de peças do original com a da cópia e diz o que faltou, sobrou, saiu do lugar, mudou de texto ou de cor. | CIS, RIP, PLAYER |

## 3 motores de animação e fluidez

Nasceram da medição do Jogo das Esferas.

| Motor | O que faz | Serve para |
|---|---|---|
| [FLUIDO](fichas/FLUIDO.md) | Lê o CSS e acha as animações que travam o aparelho. Explica o que trocar e, quando a troca é segura, já entrega o CSS convertido para animação leve. | CIS, Nerael (Jogo das Esferas), MYSITE, PLAYER, Neuróbica |
| [RASTRO](fichas/RASTRO.md) | Grava um efeito quadro a quadro e devolve a mesma animação com poucos pontos, só com transform e opacity, dentro da tolerância escolhida. | CIS, Nerael (Jogo das Esferas), PLAYER, VID&A |
| [CADÊNCIA](fichas/CADÊNCIA.md) | Mede a fluidez no aparelho: quadros por segundo, quadros perdidos, maior travada e se foi piorando com o tempo. | Nerael (Jogo das Esferas), CIS, PLAYER, Studio Games |

## 5 motores de dobra

Tirados dos motores feitos para o ORIGAMI.

| Motor | O que faz | Serve para |
|---|---|---|
| [VINCO](fichas/VINCO.md) | Dobra a folha por passos do tipo leva este ponto até aquele. Devolve as camadas, os vincos (monte ou vale) e o quadro 3D do meio da dobra, sem esticar o papel. | ORIGAMI, Artezão, XODÓ, PLAYER |
| [FISCAL](fichas/FISCAL.md) | Confere uma dobra pronta: compara a folha aberta com a dobrada em 3D e acusa papel esticado, rasgado ou atravessado, dizendo quais faces. | ORIGAMI, Artezão, PLAYER, Studio Games |
| [FOLHA](fichas/FOLHA.md) | Vira a página dobrando de verdade: a folha curva sem esticar e sem entrar na mesa. Sai pronta para animação leve, só com transform. | CIS, ORIGAMI, Neuróbica, MYSITE |
| [CHARNEIRA](fichas/CHARNEIRA.md) | Contas de dobra para material com espessura: raio mínimo sem romper, material gasto na curva, número de cortes para dobrar chapa rígida e folga entre camadas. | Mesa 3D, ROBOFICINA, Artezão, ORIGAMI |
| [DOBRAS](fichas/DOBRAS.md) | O barco de papel (12 passos) e o tsuru (19 passos) com geometria exata: devolve as faces em 3D em qualquer instante de qualquer passo e confere se o papel se atravessou. | ORIGAMI, Neuróbica, PLAYER, CIS |
