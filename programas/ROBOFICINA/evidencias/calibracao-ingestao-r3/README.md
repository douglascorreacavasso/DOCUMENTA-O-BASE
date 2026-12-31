# ROBOFICINA · calibração e ingestão offline R3

Módulo de protocolo e controle de qualidade (não simulador físico, nem controle de bancada). Reaproveita o suplemento R2, sem duplicar sua análise ou os motores do ROBOFICINA. Para futuras medições civis de peças/ambiente estático e objetos inertes, a coleta real exigiria profissional qualificado, segurança física e autorização próprias. Nenhum ajuste automático, execução de equipamento, receita de atuação, firmware ou fabricação é gerado.

## Arquivos

- `schema.json`: 13 grandezas SI explícitas, sessão e linhas longas, critérios documentais.
- `template-sessao.json`: campos nulos para preencher com origem verificada; não valores-padrão.
- `template-medicoes.csv`: cabeçalho para registro de dados por amostra (decimal ponto, UTF-8); não preencher com número fictício fora do teste.
- `fixture-sessoes.json` e `fixture-medicoes.csv`: duas sessões sintéticas de pose x com dois grupos distintos. Números, datas, sensor, condições e incerteza inventados. NÃO usar como valores de material ou configuração.
- `gate.py`: validador puro, sem I/O externo, autorização ou integração; valida estrutura, separação, coerência e hashes declarados.
- `test_gate.py` e `qa.json`: 43 controles reproduzíveis; arquivo R2 pinado por Git blob, QA de projeção CSV↔JSON.

## Registro e cadeia de qualidade

1. Identificar peça/lote, configuração geométrica e ambiente, versão do modelo, procedimento e data de aquisição; distinguir massa, dimensão, ângulo, instante, pose por componente, torque, corrente, coeficiente de atrito e folga linear/angular. O campo comum de incerteza guarda unidade da grandeza; informar método, cobertura e referência.
2. Capturar identificação e tipo do instrumento, resolução/unidade, evidência de calibração, escopo da calibração e validade; referência declarada independente do próprio dispositivo sob avaliação, sistema de coordenadas e incerteza documentados.
3. Manter tabela longa, uma única quantidade e unidade por sessão. Para pose 3D, registrar sessões x/y/z e orientação com frame comum; não calcular uma métrica de orientação sem convenção e associação verificadas. Para temperatura, registrar condição em kelvin, sem substituir por temperatura ambiente presumida. Unidades explícitas normalizadas apenas com conversão registrada externamente. Nulo significa desconhecido. Medições estáticas podem deixar timestamp nulo; séries temporais precisam de índice e tempo monotonicamente crescente. Não reordenar arquivos para fabricar sincronia.
4. Verificar deriva pré/pós em uma referência independente com critério previamente definido e registrado, sem inventar limite. Preservar os dois valores, unidade e evidência. Limite simbólico não é especificação de segurança. A deriva acima do critério ou sem prova exige retenção. Sem instruir como acionar um equipamento real.
5. Preservar grupos por família de configuração física. Resolver aliases/lotes vinculados antes de congelar a partição; o gate detecta IDs iguais nos dois conjuntos, mas NÃO prova por si que IDs diferentes correspondam a configurações realmente distintas. Hash de atribuição amarra grupo e tipo de partição declarados em cada sessão; não é assinatura de autoria nem prova de congelamento cronológico.
6. Validar a projeção CSV do JSON (campos, ordem, valores tipados). Hashes informados no conjunto local exigem confirmação externa dos bytes e da autoria; fixture só verifica vínculo do próprio conteúdo. Gate tem saída hold_quality, structurally_reviewable_fixture ou structurally_reviewable_declared_local. **Nenhum estado autoriza promoção, construção, teste físico, ativação ou certificação**.

## Grafo consultivo
Conectar source→session→measurement, instrument→calibration, measurement→independent_reference, session→conditions, split→configuration_family, quality_issue→held_session. Unidade e incerteza são propriedades textuais/documentais com proveniência; não escrever parâmetros de motores. Guardar fonte, SHA, escopo epistêmico, revisão manual e razão de abstenção. Até uma futura integração própria exigir comparação por grupos, referência independente autenticada, sensor/calibração e metadados completos, manter estado documental. Reaproveitar FDM/validação física existentes por referências, não duplicar tratamentos.

## Controles com dados públicos R2
O QA consulta o recibo agregado R2 (blob Git c9f2e3ec928e7d87fac834649ad77267c2fb2c89), não cria amostras físicas fictícias:
- **Anéis**: arquivo não declara unidade cartesiana nem timestamps; referência do controlador não é instrumento externo independente, x_ref não é simulador; sem evidência de calibração/deriva. Hash/pareamento e holdout por encaixe continuam válidos como evidência documental.
- **Líquido**: segundos e mm, grupo holdout por trajetória e arquivo verificados, mas não há prova de referência metrológica independente, deriva/calibração nem pose do robô. Não reclassificar como erro de pose.
- Ambos permanecem documentary_only com promoção falsa. Fixture positiva apenas estrutural, 43/43 testes incluindo 13 unidades, referência, timestamp, configuração, deriva, adulteração de conteúdo e CSV.

Reprodução: executar `python -B test_gate.py` neste diretório do ramo candidato (stdlib, sem rede). O arquivo R2 deve estar um nível acima, intocado. Nenhum dado pessoal ou de produção.
