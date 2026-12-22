# ESFINGE

Ajusta várias fórmulas concorrentes aos dados e escolhe o próximo ponto a testar: aquele onde elas mais discordam.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/esfinge/0.1.0/`
- Linguagem: Python. Depende de: numpy
- Serve para: CAIN, MRC, MOTRIZ
- Peças reais usadas: `fabricade-formula-engine:_fit`, `fabricade-formula-engine:evaluate`, `fabricade-formula-engine:metrics`

## Como funciona

Ajusta sete famílias de fórmula (reta, parábola, cúbica, seno, raiz, exponencial e inverso) aos dados. Fica com as que erram pouco e olha onde elas mais discordam entre os pontos que você ainda pode testar. Esse é o próximo teste, porque é o que mais separa as rivais.

## Como ligar num programa

Mandar o que já mediu e a lista de medições possíveis; fazer a medição indicada e repetir.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `x` | lista_numeros | sim | valores já testados |
| `y` | lista_numeros | sim | resultado de cada x |
| `candidatos` | lista_numeros | sim | valores de x que ainda dá para testar |

## Exemplo real

Entrada:

```json
{
 "x": [
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7
 ],
 "y": [
  1,
  3,
  9,
  19,
  33,
  51,
  73,
  99
 ],
 "candidatos": [
  1.5,
  3.5,
  12
 ]
}
```

Saída, executada para esta ficha:

```json
{
 "melhor": "parabola",
 "formula": "(1.0000000000000069)*(1)+(2)*(x**2)",
 "rivais": [
  "parabola",
  "cubica",
  "reta"
 ],
 "encaixe_exato": true,
 "proximo_teste": 12.0,
 "discordancia": 134.0
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 6.87 ms por chamada · pico 8.0 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Trabalha com uma variável só (x e y).
- Se a lei verdadeira não estiver nas sete famílias, devolve a mais parecida.
- Precisa do numpy.
