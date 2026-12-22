# MÉTRON

Transforma número, texto ou grafo na mesma ficha de medidas, pra o MRC e o MRCF lerem tudo igual. Foto, som e 3D ainda não.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/metron/0.1.0/`
- Linguagem: Python. Depende de: numpy
- Serve para: MRC, MRCF, Fábrica de Regras
- Peças reais usadas: `marketronutil:media`, `marketronutil:mediana`, `marketronutil:desvio_padrao`, `marketronutil:inclinacao`, `marketronutil:tokens`, `marketronutil:tf_idf`, `fabricametacognic-fabrica:graph_profile`

## Como funciona

Transforma número, texto ou grafo numa ficha com nomes fixos: média, mediana, inclinação, vocabulário, entropia, nós, arestas e outros. O mesmo leitor de padrões serve para os três.

## Como ligar num programa

Passar tudo pelo MÉTRON antes de mandar ao MRC.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `tipo` | texto | sim | numeros, texto ou grafo |
| `dado` | qualquer | sim | o conteúdo a medir |

## Exemplo real

Entrada:

```json
{
 "tipo": "numeros",
 "dado": [
  1,
  2,
  3,
  4,
  5
 ]
}
```

Saída, executada para esta ficha:

```json
{
 "tipo": "numeros",
 "medidas": {
  "desvio": 1.581139,
  "inclinacao": 1.0,
  "maximo": 5.0,
  "media": 3.0,
  "mediana": 3.0,
  "minimo": 1.0,
  "n": 5.0
 }
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 0.17 ms por chamada · pico 1.1 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Foto, som e 3D ainda não entram.
- A ficha resume: não dá para voltar ao dado original.
- Precisa do numpy.
