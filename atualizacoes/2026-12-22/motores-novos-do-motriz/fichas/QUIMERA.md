# QUIMERA

Simula o braço levando a carga, calcula quanto a garra e o motor gastam por viagem e compara com o que foi medido de verdade.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/quimera/0.1.0/`
- Linguagem: Python. Depende de: numpy
- Serve para: ROBOFICINA, Mesa 3D
- Peças reais usadas: `praxismotor-de-ma-physics3d:simulate`, `praxismotor-de-ma-physics3d:Scenario`, `xododesgaste-modelo:dano_por_minuto`, `xododesgaste-modelo:PECAS`, `xododesgaste-modelo:TERRENOS`

## Como funciona

Simula o braço levando a carga, com massa e atrito. Do tempo simulado e do esforço, calcula o desgaste de garra, motor e braço por viagem. Se você informar o tempo e o desvio reais, devolve o fator de correção.

## Como ligar num programa

Medir uma viagem real, comparar e usar 'fator_tempo' para corrigir a simulação.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `massa_kg` | numero | sim | peso da carga |
| `atrito` | numero | sim | atrito entre garra e peça |
| `tempo_real_s` | numero | não | tempo medido na máquina |
| `desvio_real_m` | numero | não | desvio medido na máquina |

## Ajustes

| Nome | Padrão | Faixa | O que muda |
|---|---|---|---|
| `capacidade_kg` | 1.0 | 0.1 a 50 | carga máxima do braço |

## Exemplo real

Entrada:

```json
{
 "massa_kg": 0.25,
 "atrito": 0.6,
 "tempo_real_s": 12.0
}
```

Saída, executada para esta ficha:

```json
{
 "levou": true,
 "motivo": "Transporte concluído",
 "tempo_simulado_s": 7.05,
 "viagens_ate_trocar": {
  "garra": 3166,
  "motor": 6333,
  "braco": 5541
 },
 "troca_primeiro": "garra",
 "fator_tempo": 1.7021,
 "precisa_calibrar": true
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 106.64 ms por chamada · pico 9.5 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Os números de desgaste vêm do modelo do XODÓ e não foram calibrados com peça real.
- Uma viagem padrão, um tipo de braço.
- Precisa do numpy.
