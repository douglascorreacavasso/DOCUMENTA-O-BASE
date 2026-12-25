# CCS/New API — trilha multidestinos: Node-RED R1

CCS R2 preservado; New API R2 preservado. Conversor experimental CLI do grafo n8n nativo para Node-RED, apenas webhook autenticado, roteamento de turno único e resposta textual. Sem Telegram, GET externo, credenciais, execução remota ou implantação no Windows. Exportação desativada; habilitação manual futura. Entrada requer a evidência exata do compilador nativo R2, verificado por SHA-256, recusando alterações e nós desconhecidos.

Evidências: 46/46 fixture/CLI e 9/9 HTTP real no Node-RED 5.0.12 em loopback, incluindo 404 desativado, respostas corretas e 401. Falha inicial de inicialização do harness corrigida aguardando flows:started. Código candidato publicado e quatro arquivos relidos e comparados byte a byte: https://github.com/douglascorreacavasso/CCS---CRIA-CHAT-STUDIO-V12.3/tree/19ee29c1ae3b699af7c268a4f6fccd1d1cd0807e/experimentos/ccs-nodered-r1 .

Pendência: integrar operação e tela New API/CCS, configuração por cliente, segurança de deploy e outros tipos. Não aprovado como migração geral; Climex e main não alterados.
