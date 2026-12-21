# Ícone Android (APK) — NERAEL · Jogo das Esferas

Definido em 21/12/2026. Ícone de computador continua em `../D14-I00 - ICONE oficial (padrão do jogo, 21-12-2026) - NERAEL - Jogo das Esferas.png`; este é o pacote do celular.

## Como usar
Copiar a pasta `res/` por cima de `android/app/src/main/res/` (Capacitor/TWA/Android Studio). O `AndroidManifest.xml` deve ter `android:icon="@mipmap/ic_launcher"` e `android:roundIcon="@mipmap/ic_launcher_round"`.

## Conteúdo
- `res/mipmap-anydpi-v26/ic_launcher.xml` e `ic_launcher_round.xml` — ícone adaptativo (Android 8+) com camadas de fundo, frente e monocromática (ícone temático do Android 13+).
- `res/mipmap-{mdpi,hdpi,xhdpi,xxhdpi,xxxhdpi}/` — camadas de 108 dp (108 a 432 px) e ícones antigos `ic_launcher.png` / `ic_launcher_round.png` de 48 dp (48 a 192 px).
- `D14-APK - Play Store 512.png` — ícone da loja, 512×512, quadrado cheio (a loja arredonda).
- `D14-APK - previa das mascaras.png` — como fica em círculo, squircle, quadrado, gota e no tema do Android 13.

## Regras do desenho
- Fundo cheio sem cantos transparentes (o Android recorta).
- Desenho principal dentro da zona segura de 66 dp; o recorte visível é de 72 dp.
- Mesmas cores e símbolo do ícone de computador.

> Nota: Em paralelo, outra sessão fez em 21/12 um ícone de APK recortando as 3 esferas da tela de carregamento (repo nerael-jogo-esferas/android-app). Escolher um dos dois como oficial.

![prévia](D14-APK%20-%20previa%20das%20mascaras.png)
