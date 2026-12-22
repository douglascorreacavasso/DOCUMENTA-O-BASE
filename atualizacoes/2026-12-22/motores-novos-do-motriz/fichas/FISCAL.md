# FISCAL

Confere uma dobra pronta: compara a folha aberta com a dobrada em 3D e acusa papel esticado, rasgado ou atravessado, dizendo quais faces.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/fiscal/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: ORIGAMI, Artezão, PLAYER, Studio Games
- De onde vem: M12 (camadas) e M15 (juiz do movimento), regras reescritas em Python

## Como funciona

Mede as distâncias dentro de cada face aberta e dobrada: se mudou, esticou. Pontos que eram o mesmo no papel aberto precisam continuar juntos: se separaram, rasgou. Para cada par de faces, calcula o trecho em que as duas se cruzam com papel dos dois lados: se existe, atravessou.

## Como ligar num programa

Rodar em alguns instantes de cada animação de dobra antes de publicar.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `aberta` | lista | sim | faces da folha aberta, cada uma com pontos [x,y] |
| `dobrada` | lista | sim | as mesmas faces, na mesma ordem, com pontos [x,y,z] |

## Saídas

| Nome | Tipo | O que é |
|---|---|---|
| `aprovada` | booleano | verdadeiro se não achou problema |
| `contagem` | objeto | quantos de cada tipo |
| `problemas` | lista | tipo, faces e tamanho de cada um |
| `maior_esticada` | numero | maior mudança de distância |
| `faces` | inteiro | faces conferidas |

## Ajustes

| Nome | Padrão | Faixa | O que muda |
|---|---|---|---|
| `tolerancia` | 1e-06 | 1e-09 a 0.05 | erro aceito, como fração do tamanho da folha |

## Exemplo real

Entrada:

```json
{
 "aberta": [
  [
   [
    0,
    0
   ],
   [
    0.5,
    0
   ],
   [
    0.5,
    1
   ],
   [
    0,
    1
   ]
  ],
  [
   [
    0.5,
    0
   ],
   [
    1,
    0
   ],
   [
    1,
    1
   ],
   [
    0.5,
    1
   ]
  ]
 ],
 "dobrada": [
  [
   [
    0,
    0,
    0
   ],
   [
    0.5,
    0,
    0
   ],
   [
    0.5,
    1,
    0
   ],
   [
    0,
    1,
    0
   ]
  ],
  [
   [
    0.5,
    0,
    0.0
   ],
   [
    0.5,
    0,
    0.5
   ],
   [
    0.5,
    1,
    0.5
   ],
   [
    0.5,
    1,
    0.0
   ]
  ]
 ]
}
```

Saída, executada para esta ficha:

```json
{
 "aprovada": true,
 "contagem": {
  "esticou": 0,
  "rasgou": 0,
  "atravessou": 0
 },
 "problemas": [],
 "maior_esticada": 0.0,
 "faces": 2
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 0.51 ms por chamada · pico 1.0 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- As faces precisam ser planas e convexas.
- Duas faces deitadas no mesmo plano não contam como atravessadas. Para ordem de camadas, use o DOBRAS.
- Limite de 600 faces.
