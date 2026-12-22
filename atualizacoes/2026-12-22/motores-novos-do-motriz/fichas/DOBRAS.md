# DOBRAS

O barco de papel (12 passos) e o tsuru (19 passos) com geometria exata: devolve as faces em 3D em qualquer instante de qualquer passo e confere se o papel se atravessou.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/dobras/0.1.0/`
- Linguagem: JavaScript. Depende de: Node.js 22.15 ou mais novo
- Serve para: ORIGAMI, Neuróbica, PLAYER, CIS
- De onde vem: motores de dobra M11, M12, M13, M15 e M16, código original

## Como funciona

Junta os motores M11 (estados), M12 (camadas), M13 (dobras compostas), M15 (juiz do movimento) e M16 (abertura da vela). Cada passo guarda para onde vai cada face. O motor calcula a posição das faces em qualquer instante e o juiz conta quantas se atravessam, dando a cada camada uma espessura mínima.

## Como ligar num programa

Pedir o passo e o progresso e desenhar 'faces' em 3D.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `modelo` | texto | sim | barco ou tsuru |
| `passo` | inteiro | sim | de 1 a 12 no barco e de 1 a 19 no tsuru |
| `progresso` | numero | não | 0 = começo do passo, 1 = fim |
| `espessura` | numero | não | distância entre camadas, de 0 a 0,01 da folha |

## Saídas

| Nome | Tipo | O que é |
|---|---|---|
| `titulo` | texto | nome do passo |
| `texto` | texto | explicação do passo |
| `total_passos` | inteiro | passos do modelo |
| `total_faces` | inteiro | faces do modelo |
| `faces` | lista | faces em 3D neste instante |
| `aberta` | lista | as mesmas faces na folha aberta |
| `atravessando` | inteiro | pares de faces que se cruzam |
| `erros_de_camada` | inteiro | erros na pilha; vazio no meio do movimento |

## Exemplo real

Entrada:

```json
{
 "modelo": "barco",
 "passo": 1,
 "progresso": 0
}
```

Saída, executada para esta ficha:

```json
{
 "titulo": "Dobre a folha ao meio, de cima para baixo",
 "texto": "A dobra fica no alto.",
 "total_passos": 12,
 "total_faces": 36,
 "faces": [
  [
   [
    0.25,
    0.25,
    0
   ],
   [
    0,
    0,
    0
   ],
   [
    0.25,
    0,
    0
   ]
  ],
  [
   [
    0.25,
    0,
    0
   ],
   [
    0,
    0,
    0
   ],
   [
    0.25,
    -0.25,
    0
   ]
  ],
  [
   [
    -0.25,
    0,
    0
   ],
   [
    0,
    0,
    0
   ],
   [
    -0.25,
    0.25,
    0
   ]
  ],
  [
   [
    0,
    0,
    0
   ],
   [
    -0.25,
    0,
    0
   ],
   [
    -0.25,
    -0.25,
    0
   ]
  ],
  [
   [
    0.5,
    0.5,
    0
   ],
   [
    0.5,
    0.7071068,
    0
   ],
   [
    0.2928932,
    0.7071068,
    0
   ]
  ],
  [
   [
    0.2928932,
    -0.7071068,
    0
   ],
   [
    0.5,
    -0.7071068,
    0
   ],
   [
    0.5,
    -0.5,
    0
   ]
  ],
  [
   [
    -0.2928932,
    0.7071068,
    0
   ],
   [
    -0.5,
    0.7071068,
    0
   ],
   [
    -0.5,
    0.5,
    0
   ]
  ],
  [
   [
    0,
    0.25,
    0
   ],
   [
    0,
    0,
    0
   ],
   [
    0.25,
    0.25,
    0
   ]
  ],
  [
   [
    0.2071068,
    0.7071068,
    0
   ],
   [
    0,
    0.7071068,
    0
   ],
   [
    0,
    0.5,
    0
   ]
  ],
  [
   [
    -0.5,
    -0.7071068,
    0
   ],
   [
    -0.2928932,
    -0.7071068,
    0
   ],
   [
    -0.5,
    -0.5,
    0
   ]
  ],
  [
   [
    0.25,
    -0.25,
    0
   ],
   [
    0,
    0,
    0
   ],
   [
    0,
    -0.25,
    0
   ]
  ],
  [
   [
    0,
    -0.7071068,
    0
   ],
   [
    0.2071068,
    -0.7071068,
    0
   ],
   [
    0,
    -0.5,
    0
   ]
  ],
  [
   [
    -0.25,
    0.25,
    0
   ],
   [
    0,
    0,
    0
   ],
   [
    0,
    0.25,
    0
   ]
  ],
  [
   [
    0,
    0.7071068,
    0
   ],
   [
    -0.2071068,
    0.7071068,
   
… (cortado: 8375 letras no total)
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 15.26 ms por chamada · pico 10.5 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Precisa do Node.js 22.15 ou mais novo no PC. No site funciona direto.
- Por enquanto só barco e tsuru.
- Papel rígido entre os vincos: não mostra a folha curvando.
