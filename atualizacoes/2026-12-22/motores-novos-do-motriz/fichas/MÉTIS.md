# MÉTIS

Faz o plano, executa em simulação, percebe a falha no meio, bloqueia o que quebrou e replaneja de onde parou.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/metis/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: BIM, RIP Studio, ROBOFICINA
- Peças reais usadas: `mnemosmotor-de-ap-core:digest`, `fabricade-receita-receitas-v31:conformidade`, `fabricade-receita-receitas-v31:obj`, `fabricade-receita-receitas-v31:nomes`, `fabricade-receita-receitas-v31:grupos`, `fabricade-receita-receitas-v31:universo`, `fabricade-receita-receitas-v31:estado`, `fabricade-receita-receitas-v32:replanejar`

## Como funciona

Faz o plano, executa em simulação passo a passo e, quando um passo falha, bloqueia esse passo e refaz o plano de onde parou. No fim, mede quanto o caminho feito se afastou do plano original.

## Como ligar num programa

Usar as ações reais do programa como 'acoes' e devolver o que falhou.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `fatos` | lista | sim | todos os fatos possíveis |
| `atual` | lista | sim | fatos verdadeiros agora |
| `objetivo` | lista | sim | fatos desejados |
| `acoes` | lista | sim | lista de {nome, requer, acrescenta, remove, custo} |
| `falhas` | lista | não | ações que vão falhar na simulação |

## Exemplo real

Entrada:

```json
{
 "fatos": [
  "a",
  "b",
  "c",
  "d",
  "e"
 ],
 "atual": [],
 "objetivo": [
  "e"
 ],
 "falhas": [
  "p3"
 ],
 "acoes": [
  {
   "nome": "p1",
   "acrescenta": [
    "a"
   ]
  },
  {
   "nome": "p2",
   "requer": [
    "a"
   ],
   "acrescenta": [
    "b"
   ]
  },
  {
   "nome": "p3",
   "requer": [
    "b"
   ],
   "acrescenta": [
    "c"
   ]
  },
  {
   "nome": "p3reserva",
   "requer": [
    "b"
   ],
   "acrescenta": [
    "c"
   ],
   "custo": 5
  },
  {
   "nome": "p4",
   "requer": [
    "c"
   ],
   "acrescenta": [
    "d"
   ]
  },
  {
   "nome": "p5",
   "requer": [
    "d"
   ],
   "acrescenta": [
    "e"
   ]
  }
 ]
}
```

Saída, executada para esta ficha:

```json
{
 "cumpriu": true,
 "feito": [
  "p1",
  "p2",
  "p3reserva",
  "p4",
  "p5"
 ],
 "replanejou": 1,
 "desvio_do_plano": 1,
 "diario": [
  "p1: ok",
  "p2: ok",
  "p3: falhou",
  "p3reserva: ok",
  "p4: ok",
  "p5: ok"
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
| Desempenho (tempo e memória) | passou | 0.67 ms por chamada · pico 0.7 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Executa em simulação: quem faz a ação de verdade é o programa.
- As falhas são informadas na entrada.
