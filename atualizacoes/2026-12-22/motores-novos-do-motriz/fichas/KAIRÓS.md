# KAIRÓS

Acha período e mudança de regime numa série e compara com a mesma série embaralhada. Se o embaralhado também acha, responde que não tem.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/kairos/0.1.0/`
- Linguagem: Python. Depende de: numpy
- Serve para: ASTRAL, App da Mega, VA, Bolsa
- Peças reais usadas: `fabricade-regras-signals:period_candidates`, `fabricade-regras-signals:changepoint_candidate`

## Como funciona

Procura o período que melhor repete a série e o ponto em que a média muda. Depois embaralha a mesma série 19 vezes e procura de novo. Se o embaralhado achar algo tão forte quanto o original, a resposta é 'não tem período'.

## Como ligar num programa

Passar vendas por dia, preços ou medições na ordem do tempo.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `valores` | lista_numeros | sim | 40 números ou mais, na ordem do tempo |

## Ajustes

| Nome | Padrão | Faixa | O que muda |
|---|---|---|---|
| `embaralhadas` | 19 | 19 a 199 | quantas vezes embaralha para comparar |

## Exemplo real

Entrada:

```json
{
 "valores": [
  5.0,
  1.2,
  0.4,
  2.05,
  8.25,
  3.45,
  1.1,
  5.3,
  1.5,
  0.15,
  2.35,
  8.0,
  3.2,
  1.4,
  5.05,
  1.25,
  0.45,
  2.1,
  8.3,
  3.5,
  1.15,
  5.35,
  1.0,
  0.2,
  2.4,
  8.05,
  3.25,
  1.45,
  5.1,
  1.3,
  0.5,
  2.15,
  8.35,
  3.0,
  1.2,
  5.4,
  1.05,
  0.25,
  2.45,
  8.1,
  3.3,
  1.5,
  5.15,
  1.35,
  0.0,
  2.2,
  8.4,
  3.05,
  1.25,
  5.45,
  1.1,
  0.3,
  2.5,
  8.15,
  3.35,
  1.0,
  5.2,
  1.4,
  0.05,
  2.25,
  8.45,
  3.1,
  1.3,
  5.5,
  1.15,
  0.35,
  2.0,
  8.2,
  3.4,
  1.05,
  5.25,
  1.45,
  0.1,
  2.3,
  8.5,
  3.15,
  1.35,
  5.0,
  1.2,
  0.4,
  2.05,
  8.25,
  3.45,
  1.1,
  5.3,
  1.5,
  0.15,
  2.35,
  8.0,
  3.2,
  1.4,
  5.05,
  1.25,
  0.45,
  2.1,
  8.3,
  3.5,
  1.15,
  5.35,
  1.0,
  0.2,
  2.4,
  8.05,
  3.25,
  1.45,
  5.1,
  1.3,
  0.5,
  2.15,
  8.35,
  3.0,
  1.2,
  5.4,
  1.05,
  0.25,
  2.45,
  8.1,
  3.3,
  1.5,
  5.15,
  1.35,
  0.0,
  2.2,
  8.4,
  3.05,
  1.25,
  5.45,
  1.1,
  0.3,
  2.5,
  8.15,
  3.35,
  1.0,
  5.2,
  1.4,
  0.05,
  2.25,
  8.45,
  3.1,
  1.3
 ]
}
```

Saída, executada para esta ficha:

```json
{
 "periodo": 7,
 "p_embaralhado": 0.05,
 "mudanca_em": null,
 "resposta": "repete a cada 7"
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 37.95 ms por chamada · pico 7.9 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Precisa de 40 números ou mais.
- Com 19 embaralhadas, o menor p possível é 0,05. Aumente 'embaralhadas' se precisar de mais certeza.
- A mudança de regime não passa pelo teste do embaralhado: trate como candidata.
- Precisa do numpy.
