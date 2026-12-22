# FOLHA

Vira a página dobrando de verdade: a folha curva sem esticar e sem entrar na mesa. Sai pronta para animação leve, só com transform.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/folha/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: CIS, ORIGAMI, Neuróbica, MYSITE
- De onde vem: M05 (movimento da dobra) aplicado a folha curva

## Como funciona

A página é dividida em tiras rígidas do mesmo tamanho, ligadas uma na outra. O ângulo de cada tira vai de 0 a 180 graus, com atraso maior na ponta. Como as tiras não mudam de tamanho, a página não estica. Como o ângulo nunca passa de 180 graus, ela não entra na mesa.

## Como ligar num programa

Criar uma div por tira, uma dentro da outra, e passar 'keyframes' para element.animate().

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `largura` | numero | sim | largura da página em px |
| `tiras` | inteiro | sim | em quantas tiras dividir, de 1 a 60 |
| `quadros` | inteiro | sim | quantos quadros gerar, de 2 a 240 |

## Saídas

| Nome | Tipo | O que é |
|---|---|---|
| `quadros` | lista | curva da página em cada quadro |
| `tiras` | lista | keyframes prontos de cada tira |
| `largura_da_tira` | numero | em px |
| `ponto_mais_baixo` | numero | zero = não entrou na mesa |
| `erro_comprimento` | numero | zero = não esticou |
| `como_usar` | texto | montagem no HTML |

## Ajustes

| Nome | Padrão | Faixa | O que muda |
|---|---|---|---|
| `maciez` | 0.6 | 0 a 2 | 0 = capa dura; maior = papel mais mole, a ponta sai mais tarde |

## Exemplo real

Entrada:

```json
{
 "largura": 10,
 "tiras": 2,
 "quadros": 2
}
```

Saída, executada para esta ficha:

```json
{
 "quadros": [
  {
   "t": 0.0,
   "curva": [
    [
     0.0,
     0.0
    ],
    [
     5.0,
     0.0
    ],
    [
     10.0,
     0.0
    ]
   ]
  },
  {
   "t": 1.0,
   "curva": [
    [
     0.0,
     0.0
    ],
    [
     -5.0,
     0.0
    ],
    [
     -10.0,
     0.0
    ]
   ]
  }
 ],
 "tiras": [
  {
   "tira": 0,
   "deslocar_px": 0.0,
   "keyframes": [
    {
     "offset": 0.0,
     "transform": "rotateY(0.0deg)"
    },
    {
     "offset": 1.0,
     "transform": "rotateY(-180.0deg)"
    }
   ]
  },
  {
   "tira": 1,
   "deslocar_px": 5.0,
   "keyframes": [
    {
     "offset": 0.0,
     "transform": "translateX(5.0000px) rotateY(0.0deg)"
    },
    {
     "offset": 1.0,
     "transform": "translateX(5.0000px) rotateY(0.0deg)"
    }
   ]
  }
 ],
 "largura_da_tira": 5.0,
 "ponto_mais_baixo": 0.0,
 "erro_comprimento": 0.0,
 "como_usar": "cada tira fica DENTRO da anterior, com transform-origin: 0 50% e transform-style: preserve-3d; o palco leva perspective"
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 6.88 ms por chamada · pico 0.6 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- A dobra corre paralela à lombada. Puxar pelo canto na diagonal não entra.
- Sombra e verso da página ficam por conta do site.
