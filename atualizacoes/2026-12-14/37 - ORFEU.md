# 37 - ORFEU — matriz de clonagem e córtex acústico

Revisão técnica de 14/12/2026 · Douglas Corrêa Cavasso.
Complemento ao documento Word numerado existente; preserva integralmente a edição anterior. [Código oficial](https://github.com/douglascorreacavasso/ORFEU) · [Commit observado](https://github.com/douglascorreacavasso/ORFEU/commit/3ebce153544dbf2fe0ebafb05464c382996bfbfd).

Commit a089f93cc02f cria matriz por música com seis colunas: trecho real original até 35 s, outra voz A, voz original em português, mesma voz com instrumentação alternativa, outra voz B com instrumentação alternativa e fala PT/EN. ACE-Step usa prompt/áudio de referência; XTTS gera fala; Argos traduz se disponível; Whisper alinha palavras de cada arquivo separadamente. Matriz portátil com áudio e karaoke por versão, falhas explícitas, reaproveitamento de células válidas. Não é prova de clonagem perfeita. Usar vozes/mídias autorizadas.

Commit 3ebce153544d implementa ORFEU-NGB-1: SQLite, IDs inteiros, vetores float32 em BLOB, regiões sensorial/hipocampo/córtex vocal e lexical/motora, protótipos incrementais, conexões temporais e reforço saturado, ativação ponderada usada no reconhecimento. Referências de LAB Arch-Neural V15 e NERAEL V21; não altera cérebro canônico. Migração preserva índice anterior. WAV mono 16 kHz e hash PCM separam treino de gravações inéditas. Grafo interno não deve virar ferramenta visível na interface.

**Fluxo:** referência autorizada → preparar amostras e perfis → gerar seis variantes → alinhar palavras e áudio → registrar matriz/exportação → avaliação humana e testes inéditos → atualização do córtex interno. Falha de motor não é sucesso. Comandos de instalação/diagnóstico no README; [documento técnico da matriz](https://github.com/douglascorreacavasso/ORFEU/blob/main/documentos/MATRIZ_CLONAGEM_E_GRAFO.md).

**Validação:** testes test_provas_clonagem e test_grafo_vozes constam dos commits; não reexecutados. Identidade vocal, semelhança e qualidade de síntese precisam de métricas e avaliação humana; reconhecimento não é autenticação. Capturas atuais e amostras de áudio não republicadas.

**Estado da evidência:** leitura de fontes e histórico do GitHub; não foi executado novo ensaio ou captura nesta revisão documental.
