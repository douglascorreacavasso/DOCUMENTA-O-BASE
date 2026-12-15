# 13 - Neurobica — responsividade e desempenho

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao documento Word numerado existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/Neurobica) · [Commit observado](https://github.com/douglascorreacavasso/Neurobica/commit/a46efa79d529ef97071a266579b484ecf5affb92).

Aplicativo web/offline com 103 jogos segundo README. O problema relatado foi texto ampliado e cortado após erros sucessivos no jogo das três cores, além de lentidão nas esferas no celular. Commits recentes registram revisão responsiva, pré-carregamento real de esferas, reutilização de DOM, eliminação de cálculo de layout por quadro, reserva de cenas/modelos, cadência adaptativa e renovação do cache offline. A alteração 59a3b7b59b06 afeta index.html e o gerenciamento de etapas/temporizadores.

**Fluxo:** carregar recursos e cena → preparar rodada → executar estímulos e resposta → feedback → reaproveitar cena → próxima rodada; atualização offline deve evitar mistura de versões.

**Aceitação:** Chrome desktop e celular, 320/360 px de largura, orientação dupla quando suportada, sequência de erros, texto longo e zoom, entrada e saída repetida das esferas, rede lenta e modo offline. Medir tempo de início, frames e travamentos em aparelhos reais. Não confundir este jogo interno com o repositório independente nerael-jogo-esferas.

**Telas:** captura atual de manual, feedback após erros e esferas não verificada.

**Estado da evidência:** leitura de fontes e histórico do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
