# CCS — Node-RED R3 GET controlado

Nova bancada CLI candidata, sem alterar R2 UI/New API nem Climex. Uma consulta GET JSON por ponte loopback administrada, URL fonte exata, comando normalizado e declarado, validação de status/campo, fallback textual. Exportação desativada sem credenciais. A primeira execução real detectou resposta duplicada no timeout; opção senderr:true corrigida e revalidada. 17/17 checks conversor + 22/22 Node-RED 5.0.12 real com 13 GETs mock 127.0.0.1; sem chamadas externas ou POST remoto. 3/3 arquivos relidos e verificados. Ainda não é conector produção; integração UI/New API e ponte real pendentes. Telegram, clima, POST e múltiplas ações GET fora do escopo.

Candidato com testes: https://github.com/douglascorreacavasso/CCS---CRIA-CHAT-STUDIO-V12.3/tree/ffa37fbea86452178961cdb3c0f883ff2b9e3b46/experimentos/ccs-nodered-r3
