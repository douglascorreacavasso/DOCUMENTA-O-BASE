# PROTEU

Aprende uma habilidade por demonstração num programa e reescreve pro outro, trocando peças e nome das ações. Se faltar tradução, recusa.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/proteu/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: Artezão, ORIGAMI, ROBOFICINA, XODÓ
- Peças reais usadas: `mnemosmotor-de-ap-core:digest`, `fabricade-receita-receitas-v31:obj`, `fabricade-receita-receitas-v31:nomes`, `fabricade-receita-receitas-v31:grupos`, `fabricade-receita-receitas-v31:universo`, `fabricade-receita-receitas-v31:estado`, `fabricade-receita-receitas-v32:parametricas`

## Como funciona

Tira de três ou mais demonstrações a receita comum, trocando os nomes concretos por papéis. A última demonstração fica de fora para conferir. Depois reescreve a receita com as ações e peças do outro programa. Se faltar uma tradução, recusa.

## Como ligar num programa

Levar uma dobra aprovada do ORIGAMI para o Artezão, por exemplo.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `papeis` | lista | sim | nomes genéricos das peças |
| `demonstracoes` | lista | sim | 3 ou mais {vinculos, passos} |
| `traducao` | objeto | sim | ação de origem para ação de destino |
| `novo` | objeto | sim | papel para a peça de destino |

## Exemplo real

Entrada:

```json
{
 "papeis": [
  "folha",
  "canto"
 ],
 "demonstracoes": [
  {
   "vinculos": {
    "folha": "sulfite",
    "canto": "c1"
   },
   "passos": [
    [
     "marcar",
     "sulfite",
     "c1"
    ],
    [
     "dobrar",
     "c1",
     "180"
    ],
    [
     "prensar",
     "sulfite"
    ]
   ]
  },
  {
   "vinculos": {
    "folha": "kraft",
    "canto": "c2"
   },
   "passos": [
    [
     "marcar",
     "kraft",
     "c2"
    ],
    [
     "dobrar",
     "c2",
     "180"
    ],
    [
     "prensar",
     "kraft"
    ]
   ]
  },
  {
   "vinculos": {
    "folha": "seda",
    "canto": "c3"
   },
   "passos": [
    [
     "marcar",
     "seda",
     "c3"
    ],
    [
     "dobrar",
     "c3",
     "180"
    ],
    [
     "prensar",
     "seda"
    ]
   ]
  }
 ],
 "traducao": {
  "marcar": "riscar_couro",
  "dobrar": "virar_borda",
  "prensar": "martelar"
 },
 "novo": {
  "folha": "couro",
  "canto": "aba"
 }
}
```

Saída, executada para esta ficha:

```json
{
 "transferiu": true,
 "motivo": "candidata: precisa do teste próprio do programa de destino",
 "passos": [
  [
   "riscar_couro",
   "couro",
   "aba"
  ],
  [
   "virar_borda",
   "aba",
   "180"
  ],
  [
   "martelar",
   "couro"
  ]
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
| Desempenho (tempo e memória) | passou | 0.35 ms por chamada · pico 0.7 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- A tradução das ações é você quem dá.
- O resultado é candidato: precisa do teste do programa de destino.
