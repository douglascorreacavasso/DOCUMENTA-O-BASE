# 37 — ORFEU | Mesa SMR / ASMR — 17/12/2026

[Repositório ORFEU](https://github.com/douglascorreacavasso/ORFEU) · [Commit da bancada V1](https://github.com/douglascorreacavasso/ORFEU/commit/f456b809874dc0f072ac3e971f22418a4ced7ba6) · [Especificação e roadmap](https://github.com/douglascorreacavasso/ORFEU/blob/f456b809874dc0f072ac3e971f22418a4ced7ba6/documentos/MESA_SMR_ASMR_20261217.md)

## Objetivo
Nova bancada independente de design sonoro local, preservando as bancadas e ferramentas de instalação existentes. SMR: preset de diferença acústica na faixa de 12–15 Hz, não medição EEG. ASMR: produção de texturas sonoras. Não é intervenção médica, biofeedback ou comprovação de efeito fisiológico.

## V1 implementada no código
- Gerador binaural, monaural, isocrônico e modo texturas, portadora 80–1000 Hz, diferença 0,5–45 Hz e presets Delta/Theta/Alpha/SMR/Beta/Gamma.
- Camadas de ruído branco, rosa e marrom aproximados, dois samples da Biblioteca com recorte, repetição, ganho e panorama; duração 3–180 s, fades, seed, teto de pico e métricas PCM.
- WAV float32 estéreo 48 kHz, sessão persistente em JSON local independente da porta, exportação JSON, integração com Biblioteca e Arranjador.
- Interface TRON existente, novo item de navegação, documentação e testes de síntese, persistência, API e captura visual. O instalador em BAT inclui os módulos; nova execução CI ainda precisa ser confirmada.
## Evolução planejada
Projetos nomeados e timeline de seções, automação por curvas, gravação e catálogo ASMR autorizado, espacialização HRTF, análise espectral real e LUFS/true peak, exportação de stems/pacotes, renderização longa em blocos, testes de stress e homologação nativa. Nenhum desses itens futuros é declarado concluído.
## Continuidade e evidências
A etapa 12B anterior foi preservada em branch de resgate e aprovada em 109 testes de auditoria e 36 por sistema (núcleo). A V1 SMR é uma candidata publicada após o commit local b96c757, que adicionou ferramentas de instalação sem remover arquivos anteriores. A homologação da V1 e os testes de inferência neural real continuam pendentes. Este adendo Markdown é referência corrente; o Word nº 37 e as edições mestre históricas não foram sobrescritos. Capturas reais da nova bancada serão evidência do workflow quando disponíveis.
