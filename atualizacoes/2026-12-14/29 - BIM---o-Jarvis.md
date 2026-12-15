# 29 - BIM---o-Jarvis — fluxo real e Ollama

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao documento Word numerado existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/BIM---o-Jarvis).

README blob 4e8c0b71f74b: fluxo servidor pedido → validação de modelo → consulta → resposta, com erros na etapa correta; interface rejeita duplicatas, eventos fora de ordem e modelo divergente. Seleção de qualquer modelo Ollama instalado, troca válida para próximo pedido, indicadores de voz durante fala, latência e tokens quando retornados. HTTP 429 protege concorrência; cancelar visualização não garante parar geração. Status local reabilita envio após liberação.

**Fluxo:** pedido → plano operacional → validar modelo/disponibilidade → consultar Ollama → transmitir eventos reais → resposta/voz opcional → métricas. Não é planejamento autônomo nem executor de comandos. Python 3.10+, server.py, Ollama 11434.

**Testes:** python -m unittest -v; node test_ui.mjs; integração real e cockpit em dispositivos aguardam homologação. Capturas atuais não verificadas.

**Estado da evidência:** leitura de fontes e histórico do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
