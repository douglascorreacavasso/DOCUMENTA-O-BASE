# FLUIDO

Lê o CSS e acha as animações que travam o aparelho. Explica o que trocar e, quando a troca é segura, já entrega o CSS convertido para animação leve.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/fluido/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: CIS, Nerael (Jogo das Esferas), MYSITE, PLAYER, Neuróbica
- De onde vem: peça própria, nascida da medição do Jogo das Esferas

## Como funciona

Separa as animações do CSS e olha o que cada uma muda. Transform, opacity e filtro de cor são baratos. Sombra e cor repintam. Desfoque animado não repinta, mas pesa na placa de vídeo. Tamanho e posição recalculam a página. Quando a troca é segura (posição em px, ou sombra que pulsa a partir de nenhuma), escreve o CSS novo. Quando não é, explica o que fazer.

## Como ligar num programa

Rodar sobre o CSS antes de gerar o APK.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `css` | texto | sim | texto do CSS |

## Saídas

| Nome | Tipo | O que é |
|---|---|---|
| `pesadas` | inteiro | animações que repintam ou recalculam |
| `leves` | inteiro | só transform e opacity |
| `sem_parar_pesadas` | inteiro | pesadas que nunca param |
| `achados` | lista | cada problema, onde está e o que fazer |
| `css_novo` | texto | CSS convertido |
| `aviso` | texto | o que o motor não vê |

## Exemplo real

Entrada:

```json
{
 "css": "@keyframes gira { to { transform: rotate(360deg); } } .a { animation: gira 1s infinite; }"
}
```

Saída, executada para esta ficha:

```json
{
 "pesadas": 0,
 "leves": 1,
 "sem_parar_pesadas": 0,
 "achados": [],
 "css_novo": "",
 "aviso": "confira o CSS convertido na tela: no meio do pulso o brilho cresce um pouco diferente. Este motor lê só o CSS: desenho em canvas e animação feita por JavaScript não aparecem aqui. Meça no aparelho com o CADÊNCIA."
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 0.43 ms por chamada · pico 1.2 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Não vê canvas nem animação feita por JavaScript. No Jogo das Esferas a maior causa era o canvas, e quem mostra isso é o CADÊNCIA.
- Os pesos foram conferidos no Chromium, que é a base do Edge e do WebView do Android. Outros navegadores podem diferir.
- Lê o CSS, não a página: confira o convertido na tela.
- No meio do pulso, o brilho convertido cresce um pouco diferente do original.
