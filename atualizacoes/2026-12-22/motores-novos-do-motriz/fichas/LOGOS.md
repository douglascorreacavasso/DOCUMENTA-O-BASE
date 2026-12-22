# LOGOS

Confere se um texto reescrito manteve os fatos do original: preço, contato e horário. Mede também quanto do vocabulário mudou.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/logos/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: Criador de Conteúdo, CCS, BIM, Marketron
- Peças reais usadas: `ccscria-chat-stud-analisador:analisar`, `ccscria-chat-stud-analisador:RE_PRECO`, `ccscria-chat-stud-analisador:para_numero`, `ccscria-chat-stud-analisador:RE_EMAIL`, `ccscria-chat-stud-analisador:RE_TEL`, `ccscria-chat-stud-analisador:RE_HORA`, `marketronutil:similaridade`, `marketronutil:normalizar`

## Como funciona

Tira do texto original e do reescrito os preços, e-mails, telefones e horários e compara os dois conjuntos. O que está só no original sumiu; o que está só no reescrito foi inventado. A semelhança mede quanto do vocabulário ficou igual.

## Como ligar num programa

Rodar depois de qualquer reescrita por IA e barrar quando 'fiel' for falso.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `original` | texto | sim | texto de partida |
| `reescrito` | texto | sim | texto novo a conferir |

## Exemplo real

Entrada:

```json
{
 "original": "PIZZAS\nCalabresa R$ 45,00\nWhatsApp (41) 99999-1234",
 "reescrito": "Calabresa quentinha por R$ 45,00! Chama no (41) 99999-1234"
}
```

Saída, executada para esta ficha:

```json
{
 "fiel": true,
 "sumiu": {},
 "inventou": {},
 "semelhanca": 0.4286,
 "quase_igual": false,
 "produtos": [
  {
   "nome": "Calabresa",
   "preco": 45.0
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
| Desempenho (tempo e memória) | passou | 3.21 ms por chamada · pico 1.4 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Só confere preço, e-mail, telefone e horário. Nome, prazo e promessa não são conferidos.
- Não avalia se o texto ficou bom.
