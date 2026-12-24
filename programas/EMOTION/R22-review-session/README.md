# EMOTION — R22: revisão explícita de evidência por quadro

Adendo documental específico do projeto EMOTION, 24/12/2026. A versão instalada, o documento histórico `16 - EMOTION.docx`, os modelos, as 35 telas e o material privado não foram alterados.

## Candidato e prova

[EMOTION R22 no GitHub](https://github.com/douglascorreacavasso/EMOTION/tree/fc41b27905330740866b8272ce70dca4ad3c4107/experiences/r22-review-session) — variante experimental pública, derivada de R21 sanitizada (não da fonte privada). 11/11 arquivos conferidos por leitura integral, 307 blobs da base intactos.

1. Bug reproduzido na UI pública R21: leitura de arquivo antigo concluía após seleção de nova fonte e habilitava rascunho/exportação. R22 invalida promessas por época e objeto File em contexto autorizado e vincula o recibo ao SHA-256.
2. Feedback por linha com confirmação explícita, sequência, origem/instante, histórico, deduplicação; correção editorial não reescreve referência independente nem entra em treino/rascunho. Rascunho analisado usa somente referências presentes confirmadas uma a uma.
3. Matriz de propostas e abstenções por presença, ausência e ambiguidade. Cobertura de referência de orientação calculada; zero previsões automáticas de orientação, acurácia indefinida. Alvo de olhar não estabelecido.

## Escopo comprovado

20/20 testes dirigidos; 36/36 lotes sintéticos novos frente à R21 (666 registros abstratos); 8/8 testes DOM dos handlers reais da UI. Nenhuma alegação de melhora do detector ou treino neural. Browser real bloqueado (perfil temporário EROFS, depois binário Chromium ausente; tentativa isolada autorizada sem execução do browser). Não homologado visualmente nem integrado à instalação/scanner. O teste browser fica disponível no repositório para ambiente funcional.

A auditoria R21 privada (localização/olhar/ML/persona) continua com as reprovações anteriores. Próximos passos: Chromium funcional, nova sequência local autorizada com anotação independente (reserva de vídeo nunca ajustada com resultados), e homologação do fluxo integrado por aprovação explícita. Não consultar fontes privadas externas, inferir diagnósticos ou treinar pesos automaticamente.
