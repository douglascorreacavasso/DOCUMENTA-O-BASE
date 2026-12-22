# VINCO

Dobra a folha por passos do tipo leva este ponto até aquele. Devolve as camadas, os vincos (monte ou vale) e o quadro 3D do meio da dobra, sem esticar o papel.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/vinco/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: ORIGAMI, Artezão, XODÓ, PLAYER
- De onde vem: M05 (puxar o canto) e M11 (estados da dobra), regras reescritas em Python

## Como funciona

Cada passo diz 'leve este ponto até aquele'. O vinco é a linha que fica à mesma distância dos dois pontos. As camadas que passam por cima da linha são cortadas ali e o lado que anda é espelhado, invertido e posto em cima da pilha. Como cada pedaço só é espelhado, o papel não estica. O quadro 3D gira esse lado em volta do vinco.

## Como ligar num programa

No clique, 'de' é o canto que a pessoa pegou e 'para' é onde ela soltou. Desenhar 'quadro' enquanto arrasta.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `folha` | lista | sim | [largura, altura] ou os pontos da folha |
| `passos` | lista | sim | lista de {de:[x,y], para:[x,y]} |

## Saídas

| Nome | Tipo | O que é |
|---|---|---|
| `camadas` | lista | pares [forma dobrada, mesma face na folha aberta], de baixo para cima |
| `viradas` | lista | se cada camada mostra o verso |
| `total_camadas` | inteiro | número de camadas |
| `vincos` | lista | linhas na folha aberta, com passo e tipo (vale ou monte) |
| `tamanho` | lista_numeros | largura e altura depois de dobrar |
| `erro_area` | numero | diferença de área; precisa ser zero |
| `quadro` | lista | faces em 3D no meio do último passo |

## Ajustes

| Nome | Padrão | Faixa | O que muda |
|---|---|---|---|
| `progresso` | 1.0 | 0 a 1 | quanto do último passo já foi dobrado no quadro 3D |

## Exemplo real

Entrada:

```json
{
 "folha": [
  1,
  1
 ],
 "passos": [
  {
   "de": [
    0,
    0
   ],
   "para": [
    1,
    1
   ]
  }
 ]
}
```

Saída, executada para esta ficha:

```json
{
 "camadas": [
  [
   [
    [
     1.0,
     0.0
    ],
    [
     1.0,
     1.0
    ],
    [
     0.0,
     1.0
    ]
   ],
   [
    [
     1.0,
     0.0
    ],
    [
     1.0,
     1.0
    ],
    [
     0.0,
     1.0
    ]
   ]
  ],
  [
   [
    [
     1.0,
     1.0
    ],
    [
     1.0,
     0.0
    ],
    [
     0.0,
     1.0
    ]
   ],
   [
    [
     0.0,
     0.0
    ],
    [
     1.0,
     0.0
    ],
    [
     0.0,
     1.0
    ]
   ]
  ]
 ],
 "viradas": [
  false,
  true
 ],
 "total_camadas": 2,
 "vincos": [
  {
   "passo": 1,
   "linha": [
    [
     1.0,
     0.0
    ],
    [
     0.0,
     1.0
    ]
   ],
   "tipo": "vale"
  }
 ],
 "tamanho": [
  1.0,
  1.0
 ],
 "erro_area": 0.0,
 "quadro": [
  {
   "pontos": [
    [
     1.0,
     0.0,
     0.0
    ],
    [
     1.0,
     1.0,
     0.0
    ],
    [
     0.0,
     1.0,
     0.0
    ]
   ],
   "anda": false
  },
  {
   "pontos": [
    [
     1.0,
     1.0,
     0.0
    ],
    [
     1.0,
     0.0,
     0.0
    ],
    [
     0.0,
     1.0,
     0.0
    ]
   ],
   "anda": true
  }
 ]
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 1.26 ms por chamada · pico 1.1 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Dobra todas as camadas juntas. Dobra só de cima, reversa e pétala não entram.
- A folha precisa ser convexa.
- Não simula papel mole nem colisão durante o movimento.
