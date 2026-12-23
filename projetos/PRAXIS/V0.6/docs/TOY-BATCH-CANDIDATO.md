# PRÁXIS V0.6 — lote de resumos toy, reuso exato opt-in
Autor: Douglas Corrêa Cavasso. Base DOCUMENTA-O-BASE 9edb12ecf7229c0bca9da2b0cad016dfb2acfa9a, core.py blob a924b41091dc89d5a0b2463204a52e7df686141c, SHA-256 LF canônico d21faa1bcab5f82c065075a3be50109d84003169531563381a94343b95e90113. Core idêntico ao MOTRIZ PRÁXIS 0.6.0 e preservado. Contraprovas: MOTRIZ l1-08-praxis (GARRA advisory, subprocesso caro) e commit 9c686fe (poda limite inferior 1,012×, reprovada; um fallback dominou). Nenhuma delas retunada.

## Hipótese nova e contrato limitado
A interface histórica /api/batch consulta sementes consecutivas; lotes repetidos/sobrepostos podem recomputar exatamente a mesma cena e semente. O candidato apenas reutiliza a **mesma consulta**, não modifica algoritmo de busca, geometria, verificador, trajetória, precisão ou custo retornado. API nova totalmente independente de run.py, sem memória/catalogo, sem ações físicas, sem fornecer trajetórias, pontos, fases, comandos de robô, drone ou hardware. Aceita somente os sete cenários virtuais toy fixos do próprio módulo (revisões 0/1) e sementes inteiras. Nenhuma geometria fornecida pelo usuário, nenhuma conexão externa. Saída apenas resumo: semente, status verificado, comprimento e estratégia; ou motivo de abstenção nativo.

Cache RAM por chamada, máximo 32 registros e 2048 amostras internas por plano, sem persistência. Chave inclui hash core, nome, estado completo da cena (todas as propriedades, floats binários sem arredondamento) e semente. Hits positivos passam pelo verificador original novamente. Se verificação recusar, invalida e roda busca original; erro determinístico PlanError conserva a mesma abstenção, não prova que uma rota inexistiria. Mudança de cena/semente/núcleo não reaproveita entrada antiga; integridade do core é pré-requisito, senão desativa cache e preserva baseline. Controle frio mede custo extra. Default desligado. Nenhuma alteração no motor/planner original ou interface legada.

Entrada: schema="praxis.toy-summary-batch/1", origin="synthetic-toy", experimental=true/false, batches=[{"scene":"dev_clear","revision":0,"seed":123,"count":2}]. Máximo 16 lotes / 64 consultas totais. API Python praxis.toy_batch.run(request). CLI local stdin: python -B -m praxis.toy_batch. HTTP opcional: python -B -m praxis.toy_batch --serve (somente loopback, rota POST /api/toy-summary-batch, valida Host/Origin, sem navegador); servidor não inicia automaticamente. Nenhuma execução em hardware, instalação ou acesso a bancos/saves/NERAEL.

## Prova pré-fixada
Protocolo LF SHA-256 038e5ca1bcc42b0fc1b92319226dcf6b45dcaa89909d6f4b7cb71da9a50e2bd4. Dev: 2 cenas novas, 19 consultas, 2,027×. Holdout fixado antes do dev: 5 cenas novas, 46 consultas por rodada (3 lotes sobrepostos por cena + revisão geométrica), 3 rodadas A/B alternadas. Sementes novas: 31007+ offsets; controle frio 88003+; nenhuma semente/cena das rejeições anteriores. Wall clock Windows Python, inclui JSON, validação, busca, verificação nativa a cada positivo e serialização; nenhum cache entre rodadas.

| Métrica | A original (sem cache) | B cache exato |
|---|---:|---:|
| Tempo total 3 rodadas | 54,2859 s | 26,1531 s |
| Consultas por rodada | 46 | 46 |
| Resultados por rodada verificados | 9 | 9 |
| Abstenções por rodada | 37 | 37 |
| Busca original por rodada | 46 | 21 |
| Hits por rodada | 0 | 25 |

2,076× (redução de 51,82%). Equivalência integral 138/138 consultas de resumo (inclusive comprimentos, estratégias e mensagens de abstenção), revisão de cena miss/igualdade em todos os três pares. Controle frio só consultas inéditas +1,93% (B/A 1,0193, 0 hits). 6/6 gates pré-fixados. **Limite/contraprova:** 37/46 consultas de cada rodada abstêm; boa parte do ganho resulta de evitar repetir buscas negativas caras. Não é ganho em uma cena nova, não generaliza para conjunto sem repetição, e não torna a busca original melhor. Nenhuma promoção ou ativação produtiva.

Regressão 9/9 grupos unittest em Windows E: isolado: fonte, default off, revalidação positiva, invalidação de cache corrompido, abstenção exata, mudança de todos campos da chave, eviction, fallback por pin, rejeições, CLI e HTTP reais. Receipts dev/holdout e protocolo em experiments/toy_batch. Reproduzir apenas em checkout de QA com Python já instalado: PYTHONPATH aponta à raiz V0.6; python -B tests/test_toy_batch.py. Não instalar.

## Descendentes: não reclassificar
Triagem pública MOTRIZ consolidado-154: 15 descendentes L3-04 HERMES, L3-07 APRENDIZ, L4-15 Mão Treinada, L4-16 Mão de Tela, L5-02 CIS, L5-03 RIP, L5-04 RIP Studio, L5-05 ROBOFICINA, L5-08 ORIGAMI, L5-09 Artezão, L6-03 Clonador, L6-04 Fábrica Física, L6-09 Ateliê Digital, L7-02 Criador de Motores e Programas e L7-03 BIM completo. Somente o mecanismo de reuso exato de resposta virtual é elegível para nova prova de desempenho em consumidores virtuais, se de fato houver consultas repetidas. Não resolve percepção, semântica, física, fabricação, robótica, manipulação, atuação da tela ou qualquer bloqueio herdado; portanto nenhuma dessas 15 receitas é promovida ou considerada concluída. 