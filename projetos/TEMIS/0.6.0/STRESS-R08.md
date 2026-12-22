# TÊMIS R08: frequência de excedência sob estresse sintético

Experimento offline de uma bancada fictícia. Não é uma ferramenta para risco de
pessoas, finanças, medicina ou segurança, não gera recomendações e não é um
módulo de produção. Não há chamada da UI nem ajuste automático de limiar.
A única extração do backtest existente é a função diagnóstica binária de cobertura
nominal a 5%; o adaptador no caminho original preserva a assinatura e o
`InputError`. O restante do backtest não muda e não foi executado porque a
cópia oficial não inclui temis/core.py.

Estima a frequência de excedência por regime usando contagens suavizadas e
intervalo de Wilson aproximado. Abstenção quando não conhece o regime, faltam
observações ou o intervalo é largo; esses intervalos não incluem risco de
mudança de distribuição. A calibração depende do regime correto ser fornecido.

Treino com 2.400 observações geradas (seed 813); três blocos futuros independentes
de 1.200 observações cada com seeds 814–816. Previsões sempre depois do último
treino, sem atualização no teste. Brier (menor é melhor, nas mesmas linhas aceitas):

| Reserva | Por regime | Histórico agregado | Nominal 5% | Abstenções |
|---|---:|---:|---:|---:|
| Nova mistura conhecida | 0,1311 | 0,1497 | 0,1555 | 0 |
| Mistura com regime inédito | 0,1256 | 0,1513 | 0,1572 | 304 |
| Deriva sem novo rótulo | 0,1816 | 0,2131 | 0,2230 | 0 |

Detecta rótulo novo, mas não detecta deriva silenciosa: não é um semáforo de
aprovação. Os dados não representam desempenho em nenhum sistema real.
Testes: quatro unitários e comparação de 128 sequências com a função original.
Não houve alteração ou validação de instalador/UI.

```sh
PYTHONPATH=. python tools/stress_r08_benchmark.py
PYTHONPATH=. python -m unittest discover -s tools -p test_stress_r08.py -v
```
