# ROBOFICINA — dados dimensionais FDM R2 (evidência civil, candidata)

## Fonte lida e direitos

Messimer, S. L.; Pereira, T. R.; Patterson, A. E.; Lubna, M.; Drozda, F. O. (2019). DOI [10.3390/jmmp3010006](https://doi.org/10.3390/jmmp3010006). [Artigo original, tabelas 2–13 e método](https://www.mdpi.com/2504-4494/3/1/6), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Extração nossa dos **valores numéricos agregados** publicados, organização CSV e cálculos derivados. Não são dados brutos individuais. A fonte descreve 2.310 corpos de prova, 6.930 medidas originais e 10 corpos distintos por condição. Os 231 grupos completos de tabelas 2–12 foram efetivamente lidos: 11 materiais × 3 orientações × 7 ângulos de raster, 693 médias dimensionais e erros-padrão. As configurações experimentais da tabela 13 foram preservadas como metadados históricos, não recomendações.

Tentativas de obtenção do XLSX suplementar anunciado (126 KB) e do conjunto [Aktepe e Ergün, 2026, versão 1 CC BY](https://data.mendeley.com/datasets/zd6td6svd6/1), DOI 10.17632/zd6td6svd6.1, retornaram HTTP 403 no computador cloud. A página do Mendeley descreve 500 experimentos, mas não houve acesso aos registros; **zero medidas Mendeley ingeridas**. Nenhum contorno ao bloqueio e nenhum hash inventado do XLSX, nem suposta replicata criada a partir das médias.

## Dados entregues

- [Observações CSV](fdm-observations-r2.csv) — SHA256 `c8863cbeb3a3e032d414207b9988b0a37f8d1536c54f4bbcbff5470378c83d36`.
- [Grafo candidato e metadados](fdm-graph-r2.json) — SHA256 `60dab2f46f6832a6d7eba0512a379aaebb40b151430abe6cd386bbe6e610b8ca`. Chaves condição/material/eixo, fonte, condição de processo, n, resolução, incerteza não conhecida, estado HOLD do MPE, explicitamente sem aprovação física.
- [QA numérico](fdm-qa-r2.json) — resultados reprodutíveis a partir de CSV. Representação textual **normalizada** das linhas consultadas via web: SHA256 `d9f4a5ed729a4d5fa8b2bb802803a1830a62cd173f2e407e9f5b54b4c5b10e1b`; não é hash dos bytes originais do HTML ou XLSX.

As medidas provêm de corpos de geometria nominal Z=3,25, C=63,5, E=12,7 mm. Método: paquímetro com resolução de 0,01 mm; condições de medida ambientais controladas; 10 corpos por combinação, três eixos no mesmo corpo. Não tratar eixos como réplicas independentes. Os desvios são calculados das médias arredondadas e o desvio-padrão aproximado de SE × √10, sem confundir com incerteza expandida/calibração. A massa não foi medida, detalhes individuais das amostras e covariâncias não foram recuperados. 

## Controle mensurável

| Eixo | Grupos | Faixa do desvio médio de grupo (mm) | Média dos valores absolutos dos desvios de grupo (mm) | Grupos com desvio absoluto médio > 0,10 mm |
|---|---:|---:|---:|---:|
| Z |231|-0,09 a +0,12|0,025844|2|
| C |231|-0,32 a +0,35|0,134805|128|
| E |231|-0,11 a +0,19|0,040390|19|

O limiar 0,10 mm é somente um controle numérico arbitrário, **não tolerância recomendada** e não prevalência de defeitos individuais. Comparação por orientação com materiais/condições misturados é só descritiva. Os 693 módulos de desvios nominais publicados concordaram com a diferença entre média e nominal, dentro de 0,011 mm de margem de arredondamento. Porém **53 divergências de sinal** de MPE publicado no eixo E para médias afastadas de mais de 0,015 mm do nominal, e 241 discrepâncias acima de 0,2 ponto percentual em relação ao cálculo feito com médias (esse último é apenas aproximativo, pois a fórmula do artigo opera observações individuais). Mantivemos o campo publicado, marcado HOLD; não o corrigimos nem usamos para inferência. Exemplo auditável PC, orientação H, 15°: média E 12,59 mm < nominal 12,70 mm; MPE impresso +0,74%. Não inferir qual foi a causa sem XLSX original.

Validação independente em Python: SHA, chaves únicas, fatorial completo por material, 693 desvios derivados, 693 SD aproximados, verificação de erro absoluto, contagem por eixo e contradição de sinal, todos passaram. O achado de integridade semântica permanece registrado. Não equivale a caracterização do robô ou da máquina do usuário.

## Entrada candidata para grafo

Representar material/processo observado, característica geométrica, condição única e observações dos três eixos; preservar distinção entre observação, média, SE, resolução do instrumento, limites e derivação. Uma consulta sem correspondência de condições/medidas da própria peça deve devolver `INDETERMINATE` e solicitar evidência local legítima. Não extrapolar para folgas mecânicas, superfícies curvas, esforços, desempenho de juntas, outros materiais/processos/impressoras ou aprovação de uma peça. Não usar dados não medidos como rótulos. Não houve instalação, mineração em dispositivos, hardware, arquivos de usuário ou importação no grafo ativo.
