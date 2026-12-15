# 40 - Pesquisador — V4, recuperação e persistência

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao documento Word numerado existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/Pesquisador) · [Commit observado](https://github.com/douglascorreacavasso/Pesquisador/commit/499cc10203b4b3feb90a2658f3aac1e1188e70eb).

Motor de pesquisa de textos, imagens, vídeos, produtos e programas, com fontes, deduplicação, dossiês e quarentena. Commits recentes registram checkpoints parciais exportáveis, importação no histórico sem duplicar aprendizado/pesquisa, checkpoint final antes de gravação definitiva, extensão às pesquisas rápidas da API e checkpoint emergencial antes de descartar estado do motor.

**Fluxo:** pedido → coleta de fontes → validar/deduplicar → checkpoint parcial → análise/dossiê → checkpoint final → persistência; falha → preservar checkpoint → recuperar ou exportar. Requer núcleo compartilhado externo _COMUM/_NUCLEO_ROBOS conforme README. Não há compilação autônoma confirmada. [Manual](https://github.com/douglascorreacavasso/Pesquisador/blob/main/documentos/MANUAL_E_HISTORICO.md).

**Aceitação:** falhar antes/depois de gravar, retomar, não duplicar histórico, preservar fontes, não executar material em quarentena. Capturas atuais não verificadas.

**Estado da evidência:** leitura de fontes e histórico do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
