# GÊNESIS R08: fila para reavaliação de criaturas fictícias

Experimento não promovido: não há vantagem demonstrada sobre a prévia física nativa.
O código nativo V0.7 permanece intacto, inclusive evoluções, seleção e instalador.
A física mantém as mesmas quatro massas, seis molas e piso plano em todos os
ensaios. As famílias são máscaras de **acionamento** de molas (não topologias
físicas); as condições de piso variam somente em atrito (não geometria de terreno).
Não há alegação para outras topologias, terrenos, controle, criaturas reais ou UI.

`genesis.triage_r08.compare(genomes, mode='learned', friction=.8, budget=6)`
produz sugestão experimental e mede o fitness de todo finalista com o simulador
nativo de 600 passos. A previsão nunca é fitness oficial e não elimina candidatos
da evolução. Há uma vaga garantida ao melhor da prévia de 240 passos.
Falta/modelo inválido, vetores fora dos limites empíricos ou orçamento insuficiente
causam avaliação nativa completa; os limites empíricos não são certificação.
A chamada sem modo executa `exact`; remover a integração volta ao fluxo original.

O treino usa 1.280 avaliações exatas (40 lotes com 32 candidatos), modelos de
regressão ridge sobre genoma e estatísticas da prévia, calibrados por validação
separada (12 lotes). A reserva tem 24 lotes de 32; nenhuma semente, máscara de
acionamento ou valor de atrito se repete entre treino, validação e teste.
Em 24/24 lotes a prévia nativa e a fila aprendida recuperaram o ótimo do lote,
desvio médio zero, sem fallback; cada fila reavaliou 144 de 768 candidatos em
600 passos. A prévia adicional roda sobre todos os candidatos e tem custo
próprio: 0,259 s/lote na prévia e 0,265 s/lote no aprendido nesta execução.
Não foi verificada vantagem de tempo em relação ao lote exato, nem melhoria de
qualidade do aprendizado. Sem promoção.

```sh
PYTHONPATH=. python -m unittest discover -s tools -p test_triage_r08.py -v
PYTHONPATH=. python tools/triage_r08_benchmark.py
PYTHONPATH=. python tools/physics_benchmark.py --device numpy --seeds 70 --population 8 --generations 1 --steps 48 --output /tmp/genesis-native-smoke
```

A segunda chamada retreina e **reescreve** o JSON do modelo na cópia de trabalho.
Logs em evidence/triage-r08*. NumPy foi exercitado, own e SciPy passaram no
smoke. PyTorch/CUDA caíram no fallback NumPy e DEAP não estava instalado. Não
foram exercitados UI, atualização, Windows nem distribuição; a fonte integral
do Studio não está nesta pasta.
