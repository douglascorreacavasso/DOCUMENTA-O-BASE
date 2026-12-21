# 14 — nerael-jogo-esferas | ícone do aplicativo (APK) · 21/12/2026

[Índice](../../INDICE-ATUALIZADO.md) · [Word anterior (preservado)](../../14%20-%20nerael-jogo-esferas.docx) · [Repositório](https://github.com/douglascorreacavasso/nerael-jogo-esferas)

**Estado:** ícone criado e embutido no projeto Android do repositório. O APK com o ícone sai do build automático (GitHub Actions); o primeiro build automático falhou na preparação do Android SDK (`android-actions/setup-android@v3`) e foi corrigido nesta rodada — **homologação no celular pendente**.

## O ícone

Na versão APK, o ícone do Jogo das Esferas é **o recorte das 3 esferas primárias da tela de carregamento do NERAEL** — amarela, azul e rosa, em volta da esfera roxa central com a órbita —, sobre um degradê radial roxo-profundo (`#08051C` na borda) nas cores do portal. O texto "NERAEL" da arte fica de fora, porque fica ilegível no tamanho de ícone.

![Ícone do APK — 1024 px](14-nerael-jogo-esferas-icone-apk-1024.png)

Prévia em tamanho real de celular (formas recortadas pelo próprio Android: redondo e quadrado arredondado):

![Prévia do ícone em tamanhos de celular](14-nerael-jogo-esferas-icone-apk-previa.png)

Origem: recorte de `img/portal_exato.webp` (tela de carregamento do jogo):

![Recorte de origem na tela de carregamento](14-nerael-jogo-esferas-icone-apk-origem.png)

## Onde fica no repositório

| Arquivo | Para quê |
|---|---|
| `android-app/gerar_icones.py` | Gera todos os ícones a partir da arte (Pillow). Reexecutar se a arte do portal mudar. |
| `android-app/icone-1024.png` | Original em alta (documentação / loja). |
| `android-app/res/mipmap-*/ic_launcher.png`, `ic_launcher_round.png` | Ícone comum e redondo, 5 densidades (48 a 192 px). |
| `android-app/res/mipmap-*/ic_launcher_foreground.png` | Ícone adaptativo (Android 8+): camada da frente de 108 dp, arte em 76/108; fundo `#08051C`. |
| `android-app/res/drawable*/splash.png` | Tela de abertura do app (fundo do jogo + ícone), no lugar da tela padrão do Capacitor. |
| `img/icone-192.png`, `img/icone-512.png`, `img/icone-mascara-512.png` | Mesma identidade na versão web (manifest/PWA, ícone da aba, atalho no iPhone). |

O build (`android-app/ajustar_android.py`) copia esses recursos sobre os padrões do Capacitor e **falha** se faltar algum ícone. Antes, o APK saía com o ícone e a tela de abertura genéricos do Capacitor (fundo branco).

## Na mesma rodada (registro de desenvolvimento, não homologação)

- **Modo Queda v3** no layout da concept art aprovada (céu com cometas, missão, Energia Pulso, PRÓXIMA, pote de vidro, placar, poderes Ímã / Gelo do Tempo / Supernova, Guardião, gelo, combo).
- **APK:** o service worker servia a cópia antiga do jogo dentro do app; agora é removido no app e, na web, busca a versão nova primeiro.
- **Navegação:** botões "⌂ Início" e "⬇ Modo Queda" (com nome) na bancada e no tabuleiro; o botão **voltar do Android** volta uma tela em vez de fechar o app (no Modo Queda, o 1º voltar pausa). Corrigido: no tabuleiro, o canvas do mapa cobria os ícones Dica, Como jogar, Configurações e Histórico.
- **APK automático:** `.github/workflows/apk.yml` compila a cada push, confere o APK por dentro e publica em Release. Link fixo: <https://github.com/douglascorreacavasso/nerael-jogo-esferas/releases/latest/download/jogo-das-esferas.apk>. Assinatura fixa em `android-app/esferas.keystore` (pública no repositório — qualquer pessoa poderia assinar um APK com ela; aceitável para distribuição direta do jogo, trocar por segredo do GitHub antes de qualquer loja).

## Testes feitos (Chrome emulando Android em 915×412 e 780×360)

Modo Queda a 60 fps com CPU 4× mais lenta, sem erros de JavaScript; fluxo de navegação início → bancada → Modo Queda → voltar (pausa) → voltar (bancada) → voltar (início); tabuleiro → Modo Queda → voltar; nenhum botão do topo bloqueado. **Não testado:** instalação e execução em aparelho físico, e o build do APK no GitHub Actions após a correção.

## Próxima revisão técnica

Conferir o build da Release (ícone visível na lista de apps, tela de abertura, tela deitada), instalar no celular após desinstalar a versão antiga (assinatura diferente) e registrar capturas reais.
