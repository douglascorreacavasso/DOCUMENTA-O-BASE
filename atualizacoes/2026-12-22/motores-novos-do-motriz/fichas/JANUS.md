# JANUS

Compara a lista de peças do original com a da cópia e diz o que faltou, sobrou, saiu do lugar, mudou de texto ou de cor.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/janus/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: CIS, RIP, PLAYER
- Peças reais usadas: `escribariscos-estaveis:iou`, `marketronutil:similaridade`, `marketronutil:normalizar`

## Como funciona

Casa cada peça do original com a peça da cópia que mais se sobrepõe. Depois compara posição, texto e cor de cada par. O que ficou sem par faltou ou sobrou.

## Como ligar num programa

Gerar a lista de peças do original e da cópia e mandar corrigir só o que está em 'diferencas'.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `original` | lista | sim | lista de {id, caixa:[x0,y0,x1,y1], texto, cor} |
| `copia` | lista | sim | mesma lista, da cópia |

## Ajustes

| Nome | Padrão | Faixa | O que muda |
|---|---|---|---|
| `sobreposicao` | 0.3 | 0.05 a 0.95 | quanto duas caixas precisam se cobrir para serem a mesma peça |
| `tolerancia_px` | 2 | 0 a 50 | desvio de posição aceito |

## Exemplo real

Entrada:

```json
{
 "original": [
  {
   "id": "e0",
   "caixa": [
    0,
    0,
    80,
    40
   ],
   "texto": "Botão número 0",
   "cor": "#112233"
  },
  {
   "id": "e1",
   "caixa": [
    100,
    0,
    180,
    40
   ],
   "texto": "Botão número 1",
   "cor": "#112233"
  },
  {
   "id": "e2",
   "caixa": [
    200,
    0,
    280,
    40
   ],
   "texto": "Botão número 2",
   "cor": "#112233"
  },
  {
   "id": "e3",
   "caixa": [
    300,
    0,
    380,
    40
   ],
   "texto": "Botão número 3",
   "cor": "#112233"
  },
  {
   "id": "e4",
   "caixa": [
    400,
    0,
    480,
    40
   ],
   "texto": "Botão número 4",
   "cor": "#112233"
  },
  {
   "id": "e5",
   "caixa": [
    500,
    0,
    580,
    40
   ],
   "texto": "Botão número 5",
   "cor": "#112233"
  },
  {
   "id": "e6",
   "caixa": [
    0,
    60,
    80,
    100
   ],
   "texto": "Botão número 6",
   "cor": "#112233"
  },
  {
   "id": "e7",
   "caixa": [
    100,
    60,
    180,
    100
   ],
   "texto": "Botão número 7",
   "cor": "#112233"
  },
  {
   "id": "e8",
   "caixa": [
    200,
    60,
    280,
    100
   ],
   "texto": "Botão número 8",
   "cor": "#112233"
  },
  {
   "id": "e9",
   "caixa": [
    300,
    60,
… (cortado: 7574 letras no total)
```

Saída, executada para esta ficha:

```json
{
 "diferencas": [
  {
   "peca": "e0",
   "erro": "fora do lugar",
   "px": 12
  },
  {
   "peca": "e1",
   "erro": "fora do lugar",
   "px": 12
  },
  {
   "peca": "e2",
   "erro": "fora do lugar",
   "px": 12
  },
  {
   "peca": "e3",
   "erro": "fora do lugar",
   "px": 12
  },
  {
   "peca": "e4",
   "erro": "fora do lugar",
   "px": 12
  },
  {
   "peca": "e5",
   "erro": "texto",
   "semelhanca": 0.0
  },
  {
   "peca": "e6",
   "erro": "texto",
   "semelhanca": 0.0
  },
  {
   "peca": "e7",
   "erro": "texto",
   "semelhanca": 0.0
  },
  {
   "peca": "e8",
   "erro": "texto",
   "semelhanca": 0.0
  },
  {
   "peca": "e9",
   "erro": "texto",
   "semelhanca": 0.0
  },
  {
   "peca": "e10",
   "erro": "cor"
  },
  {
   "peca": "e11",
   "erro": "cor"
  },
  {
   "peca": "e12",
   "erro": "cor"
  },
  {
   "peca": "e13",
   "erro": "cor"
  },
  {
   "peca": "e14",
   "erro": "cor"
  },
  {
   "peca": "e27",
   "erro": "faltou"
  },
  {
   "peca": "e28",
   "erro": "faltou"
  },
  {
   "peca": "e29",
   "erro": "faltou"
  },
  {
   "peca": "x1",
   "erro": "sobrou"
  },
  {
   "peca": "x2",
   "erro": "sobrou"
  }
 ],
 "total": 20,
 "igual": false
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 5.22 ms por chamada · pico 0.5 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Recebe a lista de peças (caixa, texto e cor), não a imagem.
- Peça que andou muito longe conta como 'faltou' e 'sobrou'.
