# VEREDITO

Recebe vários testes de uma vez e diz quais passam do acaso, já descontando quantos testes foram olhados. Diz também quantas tentativas faltam pra poder concluir.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/veredito/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: MRC, MRCF, Marketron, Tarô, VA
- Peças reais usadas: `laboratorioesoter-estatistica:p_ajustado_bh`, `laboratorioesoter-estatistica:p_ao_menos_binomial`, `laboratorioesoter-estatistica:tentativas_para_ver_taxa`, `marketronutil:teste_ab`

## Como funciona

Cada teste vira uma probabilidade: contra o acaso, pela conta exata da binomial; A contra B, pela comparação de duas taxas. Depois todas passam juntas pela correção de Benjamini-Hochberg, que cobra mais de quem olhou muitos testes. Só recebe 'passa do acaso' quem continua abaixo do nível depois da correção e tem ganho positivo. Para teste contra o acaso, também calcula quantas tentativas seriam necessárias para confirmar a taxa vista.

## Como ligar num programa

Mandar a lista inteira de hipóteses de uma rodada e mostrar só 'aprovados'.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `testes` | lista | sim | lista de testes: {nome, n, acertos, acaso} ou {nome, a:[total,acertos], b:[total,acertos]} |

## Ajustes

| Nome | Padrão | Faixa | O que muda |
|---|---|---|---|
| `nivel` | 0.05 | 0.001 a 0.2 | risco aceito de achado falso |

## Exemplo real

Entrada:

```json
{
 "testes": [
  {
   "nome": "forte",
   "n": 200,
   "acertos": 80,
   "acaso": 0.2
  },
  {
   "nome": "ruido0",
   "n": 200,
   "acertos": 40,
   "acaso": 0.2
  },
  {
   "nome": "ruido1",
   "n": 200,
   "acertos": 41,
   "acaso": 0.2
  },
  {
   "nome": "ruido2",
   "n": 200,
   "acertos": 42,
   "acaso": 0.2
  },
  {
   "nome": "ruido3",
   "n": 200,
   "acertos": 43,
   "acaso": 0.2
  },
  {
   "nome": "ruido4",
   "n": 200,
   "acertos": 44,
   "acaso": 0.2
  },
  {
   "nome": "ruido5",
   "n": 200,
   "acertos": 45,
   "acaso": 0.2
  },
  {
   "nome": "ruido6",
   "n": 200,
   "acertos": 46,
   "acaso": 0.2
  },
  {
   "nome": "ruido7",
   "n": 200,
   "acertos": 47,
   "acaso": 0.2
  },
  {
   "nome": "ruido8",
   "n": 200,
   "acertos": 48,
   "acaso": 0.2
  },
  {
   "nome": "ruido9",
   "n": 200,
   "acertos": 49,
   "acaso": 0.2
  }
 ]
}
```

Saída, executada para esta ficha:

```json
{
 "resultado": [
  {
   "nome": "forte",
   "tipo": "contra o acaso",
   "p": 0.0,
   "ganho": 0.2,
   "tentativas_necessarias": 36,
   "p_ajustado": 0.0,
   "veredito": "passa do acaso"
  },
  {
   "nome": "ruido0",
   "tipo": "contra o acaso",
   "p": 0.52819,
   "ganho": 0.0,
   "tentativas_necessarias": null,
   "p_ajustado": 0.52819,
   "veredito": "não dá pra concluir"
  },
  {
   "nome": "ruido1",
   "tipo": "contra o acaso",
   "p": 0.45782,
   "ganho": 0.005,
   "tentativas_necessarias": 50513,
   "p_ajustado": 0.503602,
   "veredito": "não dá pra concluir"
  },
  {
   "nome": "ruido2",
   "tipo": "contra o acaso",
   "p": 0.389167,
   "ganho": 0.01,
   "tentativas_necessarias": 12697,
   "p_ajustado": 0.475649,
   "veredito": "não dá pra concluir"
  },
  {
   "nome": "ruido3",
   "tipo": "contra o acaso",
   "p": 0.324192,
   "ganho": 0.015,
   "tentativas_necessarias": 5673,
   "p_ajustado": 0.445764,
   "veredito": "não dá pra concluir"
  },
  {
   "nome": "ruido4",
   "tipo": "contra o acaso",
   "p": 0.264505,
   "ganho": 0.02,
   "tentativas_necessarias": 3208,
   "p_ajustado": 0.415651,
   "veredito": "não dá pra concluir"
  },
  {
   "nome": "ruido5",
   "tipo": "contra o acaso",
   "p": 0.211262,
   "ganho": 0.025,
   "tentativas_necessarias": 2063,
   "p_ajustado": 0.387313,
   "veredito": "não dá pra concluir"
  },
  {
   "nome": "ruido6",
   "tipo": "contra o acaso",
   "p": 0.165118,
   "ganho": 0.03,
   "tentativas_necessarias": 1440,
   "p_ajustado": 0.363259,
   "veredito": "não dá pra concluir"
  },
  {
   "nome": "ruido7",
   "tipo": "contra o acaso",
   "p": 0.126246,
   "ganho": 0.035,
   "tentativas_necessarias": 1063,
   "p_ajustado": 0.347177,
   "veredito": "não dá pra concluir"
  },
  {
   "nome": "ruido8",
   "tipo": "contra o acaso",
… (cortado: 2181 letras no total)
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 2.96 ms por chamada · pico 0.8 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- A correção controla a proporção de achados falsos, não zera o risco.
- Só vale se você mandar TODOS os testes que olhou, inclusive os que deram errado.
- Passar do acaso no passado não garante o futuro.
