# ARIADNE

Pega uma peça pronta e volta até todas as fontes, apontando qual está sem licença ou com endereço ruim.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/ariadne/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: Atalaia, Pesquisador, Marketron
- Peças reais usadas: `mnemosmotor-de-ap-core:digest`, `fabricade-receita-receitas-v31:obj`, `fabricade-receita-receitas-v31:nomes`, `fabricade-receita-receitas-v32:grafo_receita`, `pesquisadorde-mar-receitas:canonical_url`

## Como funciona

Monta o grafo 'feito de', parte da peça pronta e volta até tudo que não tem origem. Endereços iguais com rastreadores diferentes viram um só. Cada fonte sem licença ou com endereço inválido entra em 'problemas'.

## Como ligar num programa

Registrar cada etapa ao criar a peça e consultar antes de publicar.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `peca` | texto | sim | id da peça pronta |
| `itens` | lista | sim | lista de {id, url, licenca} |
| `feito_de` | lista | sim | pares [origem, resultado] |

## Exemplo real

Entrada:

```json
{
 "peca": "anuncio",
 "itens": [
  {
   "id": "foto",
   "url": "https://a.com/f.png?utm_source=x",
   "licenca": "CC0"
  },
  {
   "id": "copia",
   "url": "https://a.com/f.png",
   "licenca": "CC0"
  },
  {
   "id": "dado",
   "url": "https://b.com/d",
   "licenca": ""
  },
  {
   "id": "arte"
  },
  {
   "id": "anuncio"
  },
  {
   "id": "solto",
   "url": "https://c.com"
  }
 ],
 "feito_de": [
  [
   "foto",
   "arte"
  ],
  [
   "copia",
   "arte"
  ],
  [
   "arte",
   "anuncio"
  ],
  [
   "dado",
   "anuncio"
  ]
 ]
}
```

Saída, executada para esta ficha:

```json
{
 "fontes": {
  "https://a.com/f.png": [
   "copia",
   "foto"
  ],
  "https://b.com/d": [
   "dado"
  ]
 },
 "problemas": [
  "dado: sem licença"
 ],
 "pode_publicar": false,
 "ordem": [
  "copia",
  "dado",
  "foto",
  "arte",
  "anuncio"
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
| Desempenho (tempo e memória) | passou | 0.32 ms por chamada · pico 0.8 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Confia na licença que foi digitada: não vai ao site conferir.
- Só enxerga ligações que foram registradas.
