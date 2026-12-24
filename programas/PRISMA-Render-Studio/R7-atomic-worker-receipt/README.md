# PRISMA R7 — recibo validado antes de publicação (candidato experimental)
    
Base: R6 `2470cf9478c3a35be8bf12cd9f85a851d426fb0b`. Após a auditoria de metadados R6, testamos um novo fold ORIGAMI de cinco painéis e a criação real de cache no CLI R5, incluindo falhas na fronteira entre worker e gateway. A R6 validava o recibo quando relia o bundle *depois* de renomear a pasta temporária; portanto um recibo malformado do worker podia deixar uma chave nociva, impedir uma nova tentativa e exigir intervenção manual.

## Resultado
- Mesmos 11 controles novos: R6 4/11; R7 11/11. Compatibilidade adicional com leitura R6: 1/1, portanto R7 12/12.
- Sete falhas injetadas no worker, sem fingir execução de um encoder: frames errados, SHA ausente, contador de áudio booleano, codec errado, chave errada, duração infinita, tamanho float. R6 deixou cinco chaves corrompidas, impedindo retomada; dois casos tiveram exceções de contrato não uniformes. R7 retorna Corrupt nos sete, deixa diretório vazio, e cada retry executa efetivamente encoder/probe/decode pelo CLI original.
- Fold novo: vídeo *ilustrativo* H.264 sintético, 320×180, 12 quadros, 1s, 0 faixas de áudio, SHA-256 e1fd8cfc147b66e92e977c42c8a57109806fba58a9933d673b58be4a4692b619. R6/R7 produziram bytes idênticos; chaves distintas por fingerprint de gateway.
- Quota insuficiente após codificação: QUOTA e nenhum resíduo. Corrupção de bytes em cópia: CORRUPT, nenhum re-encode. Fonte intacta. Leitura de cache R6 legítimo sob R7: 0 encode/probe/decode.
- Fonte: R4 valida manifesto/contrato antes de criar stage, R5 e ponte ORIGAMI repinadas; inclui pin exato R6 para leitura retrocompatível, sem migração automática.
- Bateria repetível: copie a árvore local pinada R6 em `source` (R3/ORIGAMI originais exigidos pela ponte), coloque os scripts deste diretório em uma pasta privada; `python -B prepare_candidate.py; python -B audit_failure.py source; python -B audit_failure.py candidate`. O script cria fixture sintética local para teste legado, não é necessário publicar mídia. Resultados JSON preservam as falhas, não contam como treinamento.
- Não equivale a render fiel da geometria ORIGAMI, aprovação visual, avaliação de aplicativo instalado, validação contra adversário ou promoção. Sem alteração no Windows/produção, sem aprovação nem mídia externa. Não se publicou mídia neste pacote. R6 estável e histórico preservados.

## Provas
`source-proof.json`, `candidate-proof.json`; código alterado em candidate, script de reconstrução/pinos e auditoria.
