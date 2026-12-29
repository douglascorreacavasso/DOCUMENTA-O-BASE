# MRC 0.1.39 — atualização incremental de interface

[PR #6](https://github.com/douglascorreacavasso/MRC/pull/6), commit `f61b69911daf0a0e848fb38f996140381e34afce`.

O painel da Varredura inclui controle geral no topo, reutilizando a fila nativa e seus checkpoints, com distinção entre as receitas ativas concluídas, etapas puladas e versões arquivadas. O controle geral não inicia automaticamente no carregamento, não replica trabalho quando o catálogo atual já está integralmente calculado e não altera os controles individuais. As versões arquivadas exibem o estado histórico e aviso de que alternativas não substituem a validação original. Nenhum algoritmo, banco de dados, recibo, configuração ou previsão foi alterado.

Validação isolada do arquivo de interface real no Edge: 34/34 verificações com seis estados simulados, incluindo fila parada, pausada, com erro, ativa, integralmente concluída e catálogo alterado. Verificação Node e hash do arquivo instalado correspondem ao GitHub. Instalador integral não recompilado; atualização incremental aplicada à instalação 0.1.39 existente.