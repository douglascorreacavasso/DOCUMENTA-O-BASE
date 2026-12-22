# CADÊNCIA

Mede a fluidez no aparelho: quadros por segundo, quadros perdidos, maior travada e se foi piorando com o tempo.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/cadencia/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: Nerael (Jogo das Esferas), CIS, PLAYER, Studio Games
- De onde vem: peça própria

## Como funciona

Usa o intervalo entre os quadros. Conta quantos quadros cabiam em cada intervalo e não saíram, acha a maior travada e compara o primeiro terço com o último para ver se piorou.

## Como ligar num programa

No celular: guardar o horário de cada requestAnimationFrame por 10 segundos e mandar a lista.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `tempos_ms` | lista_numeros | sim | horário de cada quadro em milissegundos |

## Saídas

| Nome | Tipo | O que é |
|---|---|---|
| `fps` | numero | média de quadros por segundo |
| `quadros_perdidos` | inteiro | quadros que não saíram |
| `perdidos_pct` | numero | em porcentagem |
| `quadro_p95_ms` | numero | 95% dos quadros levaram até isso |
| `maior_travada_ms` | numero | maior espera |
| `travadas` | inteiro | esperas de 50 ms ou mais |
| `fps_no_comeco` | numero | primeiro terço |
| `fps_no_fim` | numero | último terço |
| `piorou` | booleano | caiu mais de 15% |
| `veredito` | texto | lisa, aceitável ou travando |

## Ajustes

| Nome | Padrão | Faixa | O que muda |
|---|---|---|---|
| `alvo_fps` | 60 | 24 a 240 | quadros por segundo que a tela consegue |

## Exemplo real

Entrada:

```json
{
 "tempos_ms": [
  0.0,
  16.666666666666668,
  33.333333333333336,
  50.0,
  66.66666666666667,
  83.33333333333333,
  100.0,
  116.66666666666667,
  133.33333333333334,
  150.0,
  166.66666666666666,
  183.33333333333334,
  200.0,
  216.66666666666666,
  233.33333333333334,
  250.0,
  266.6666666666667,
  283.3333333333333,
  300.0,
  316.6666666666667,
  333.3333333333333,
  350.0,
  366.6666666666667,
  383.3333333333333,
  400.0,
  416.6666666666667,
  433.3333333333333,
  450.0,
  466.6666666666667,
  483.3333333333333,
  500.0,
  516.6666666666666,
  533.3333333333334,
  550.0,
  566.6666666666666,
  583.3333333333334,
  600.0,
  616.6666666666666,
  633.3333333333334,
  650.0,
  666.6666666666666,
  683.3333333333334,
  700.0,
  716.6666666666666,
  733.3333333333334,
  750.0,
  766.6666666666666,
  783.3333333333334,
  800.0,
  816.6666666666666,
  833.3333333333334,
  850.0,
  866.6666666666666,
  883.3333333333334,
  900.0,
  916.6666666666666,
  933.3333333333334,
  950.0,
  966.6666666666666,
  983.3333333333334,
  1000.0
 ]
}
```

Saída, executada para esta ficha:

```json
{
 "fps": 60.0,
 "quadros_perdidos": 0,
 "perdidos_pct": 0.0,
 "quadro_p95_ms": 16.667,
 "maior_travada_ms": 16.667,
 "travadas": 0,
 "fps_no_comeco": 60.0,
 "fps_no_fim": 60.0,
 "piorou": false,
 "veredito": "lisa"
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 0.11 ms por chamada · pico 0.5 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Mede o que o aparelho mostrou, não a causa.
- Em tela de 90 ou 120 Hz, mude 'alvo_fps'.
- Piorar com o tempo sugere aquecimento, mas não prova.
