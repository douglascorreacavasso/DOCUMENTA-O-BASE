# RASTRO

Grava um efeito quadro a quadro e devolve a mesma animação com poucos pontos, só com transform e opacity, dentro da tolerância escolhida.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/rastro/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: CIS, Nerael (Jogo das Esferas), PLAYER, VID&A
- De onde vem: peça própria

## Como funciona

Guarda o primeiro e o último quadro e traça uma linha entre eles. Onde o original mais se afasta da linha, põe um ponto, e repete até tudo ficar dentro da tolerância. O resultado usa só transform e opacity.

## Como ligar num programa

Gravar x, y, escala, giro e opacidade a cada requestAnimationFrame e tocar com element.animate().

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `quadros` | lista | sim | lista de {t, x, y, escala, giro, opacidade}, com t em ms |

## Saídas

| Nome | Tipo | O que é |
|---|---|---|
| `keyframes` | lista | pontos prontos para element.animate() |
| `duracao_ms` | numero | duração total |
| `pontos` | inteiro | pontos que ficaram |
| `quadros_lidos` | inteiro | quadros recebidos |
| `erro_da_tolerancia` | numero | maior desvio; 1 = no limite |
| `ritmo` | texto | easing a usar |
| `css` | texto | o mesmo em @keyframes |

## Ajustes

| Nome | Padrão | Faixa | O que muda |
|---|---|---|---|
| `tolerancia_px` | 0.5 | 0.05 a 20 | desvio aceito na posição |
| `tolerancia_graus` | 0.5 | 0.05 a 20 | desvio aceito no giro |
| `tolerancia_opacidade` | 0.01 | 0.001 a 0.5 | desvio aceito na opacidade |
| `tamanho_px` | 100 | 1 a 5000 | tamanho do objeto, para medir o erro da escala em px |

## Exemplo real

Entrada:

```json
{
 "quadros": [
  {
   "t": 0,
   "x": 0
  },
  {
   "t": 10,
   "x": 2
  },
  {
   "t": 20,
   "x": 4
  },
  {
   "t": 30,
   "x": 6
  },
  {
   "t": 40,
   "x": 8
  },
  {
   "t": 50,
   "x": 10
  },
  {
   "t": 60,
   "x": 12
  },
  {
   "t": 70,
   "x": 14
  },
  {
   "t": 80,
   "x": 16
  },
  {
   "t": 90,
   "x": 18
  },
  {
   "t": 100,
   "x": 20
  },
  {
   "t": 110,
   "x": 22
  },
  {
   "t": 120,
   "x": 24
  },
  {
   "t": 130,
   "x": 26
  },
  {
   "t": 140,
   "x": 28
  },
  {
   "t": 150,
   "x": 30
  },
  {
   "t": 160,
   "x": 32
  },
  {
   "t": 170,
   "x": 34
  },
  {
   "t": 180,
   "x": 36
  },
  {
   "t": 190,
   "x": 38
  },
  {
   "t": 200,
   "x": 40
  },
  {
   "t": 210,
   "x": 42
  },
  {
   "t": 220,
   "x": 44
  },
  {
   "t": 230,
   "x": 46
  },
  {
   "t": 240,
   "x": 48
  },
  {
   "t": 250,
   "x": 50
  },
  {
   "t": 260,
   "x": 52
  },
  {
   "t": 270,
   "x": 54
  },
  {
   "t": 280,
   "x": 56
  },
  {
   "t": 290,
   "x": 58
  },
  {
   "t": 300,
   "x": 60
  },
  {
   "t": 310,
   "x": 62
  },
  {
   "t": 320,
   "x": 64
  },
  {
   "t": 330,
   "x": 66
  },
  {
   "t": 340,
   "x": 68
  },
  {
   "t": 350,
   "x": 70
  },
  {
   "t": 
… (cortado: 1687 letras no total)
```

Saída, executada para esta ficha:

```json
{
 "keyframes": [
  {
   "offset": 0.0,
   "transform": "translate(0px, 0px) rotate(0deg) scale(1)",
   "opacity": 1.0
  },
  {
   "offset": 1.0,
   "transform": "translate(100px, 0px) rotate(0deg) scale(1)",
   "opacity": 1.0
  }
 ],
 "duracao_ms": 500.0,
 "pontos": 2,
 "quadros_lidos": 51,
 "erro_da_tolerancia": 0.0,
 "ritmo": "linear",
 "css": "@keyframes rastro { 0% { transform: translate(0px, 0px) rotate(0deg) scale(1); opacity: 1; } 100% { transform: translate(100px, 0px) rotate(0deg) scale(1); opacity: 1; } }"
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 1.80 ms por chamada · pico 0.7 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Movimento sem parar de mudar de direção precisa de muitos pontos.
- Não grava cor, sombra nem forma.
- Giro e escala precisam vir como número contínuo (359 para 361, não 359 para 1).
