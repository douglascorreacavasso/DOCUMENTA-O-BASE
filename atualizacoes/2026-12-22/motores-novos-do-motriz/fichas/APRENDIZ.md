# APRENDIZ

Vê exemplos de antes e depois, descobre o que cada ação exige e muda, e monta sozinho o passo a passo pra um objetivo novo.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/aprendiz/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: RIP, Artezão, ORIGAMI, ROBOFICINA
- Peças reais usadas: `mnemosmotor-de-ap-core:digest`, `fabricade-receita-receitas-v31:aprender_acoes`, `fabricade-receita-receitas-v31:nomes`, `fabricade-receita-receitas-v32:replanejar`

## Como funciona

Compara o antes e o depois de cada demonstração. O que sempre esteve presente vira exigência e o que mudou vira efeito. Casos que deram errado e a lista de conferência derrubam regra falsa. Com as ações aprendidas, monta o caminho do estado atual ao objetivo.

## Como ligar num programa

Registrar o estado antes e depois de cada ação do usuário.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `fatos` | lista | sim | todos os fatos possíveis |
| `exemplos` | lista | sim | lista de {acao, antes, depois, deu_certo} |
| `conferencia` | lista | sim | exemplos guardados para testar o que aprendeu |
| `atual` | lista | sim | fatos verdadeiros agora |
| `objetivo` | lista | sim | fatos desejados |

## Exemplo real

Entrada:

```json
{
 "fatos": [
  "papel",
  "vinco",
  "dobrado",
  "colado",
  "pintado"
 ],
 "exemplos": [
  {
   "acao": "vincar",
   "antes": [
    "papel"
   ],
   "depois": [
    "papel",
    "vinco"
   ]
  },
  {
   "acao": "vincar",
   "antes": [
    "papel",
    "pintado"
   ],
   "depois": [
    "papel",
    "vinco",
    "pintado"
   ]
  },
  {
   "acao": "vincar",
   "antes": [],
   "deu_certo": false
  },
  {
   "acao": "dobrar",
   "antes": [
    "papel",
    "vinco"
   ],
   "depois": [
    "papel",
    "vinco",
    "dobrado"
   ]
  },
  {
   "acao": "dobrar",
   "antes": [
    "papel",
    "vinco",
    "pintado"
   ],
   "depois": [
    "papel",
    "vinco",
    "dobrado",
    "pintado"
   ]
  },
  {
   "acao": "colar",
   "antes": [
    "papel",
    "vinco",
    "dobrado"
   ],
   "depois": [
    "papel",
    "vinco",
    "dobrado",
    "colado"
   ]
  }
 ],
 "conferencia": [
  {
   "acao": "colar",
   "antes": [
    "papel",
    "dobrado",
    "pintado"
   ],
   "deu_certo": false
  }
 ],
 "atual": [
  "papel"
 ],
 "objetivo": [
  "colado"
 ]
}
```

Saída, executada para esta ficha:

```json
{
 "aprendeu": [
  "colar",
  "dobrar",
  "vincar"
 ],
 "contraexemplos": 0,
 "estado": "plano_encontrado",
 "passos": [
  "vincar",
  "dobrar",
  "colar"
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
| Desempenho (tempo e memória) | passou | 0.91 ms por chamada · pico 0.7 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Precisa de fatos escritos ('papel', 'vinco'); não aprende direto do vídeo.
- Poucos exemplos geram exigências a mais.
- Só monta passos com ações que viu.
