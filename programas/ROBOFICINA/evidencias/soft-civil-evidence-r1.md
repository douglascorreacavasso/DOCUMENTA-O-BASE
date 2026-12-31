# Mecanismos flexíveis civis — evidências experimentais R1

Referência documental candidata, sem montagem, comandos físicos, projeto de mecanismo, escolha de potência ou validação do robô. Escopo: manipulação delicada, experimentação acadêmica passiva e educação; não aplicação clínica, industrial real ou em pessoa. Licenças CC BY 4.0, [texto](https://creativecommons.org/licenses/by/4.0/). Resultados são específicos das fontes.

## Fontes com observação numérica lida

**Zhu et al. (2022)** — [DOI 10.3390/s22124532](https://doi.org/10.3390/s22124532), [artigo original](https://www.mdpi.com/1424-8220/22/12/4532). Manipulador pneumático para frutas. Tabelas 1–3 lidas integralmente: 84 células potenciais de força sob condições de ângulo/configuração diferentes; 62 valores publicados, 22 células ausentes e dois zeros explícitos. 12 valores adicionais de força em modalidades de preensão de laboratório. A fonte mede força com instrumento de bancada, mas não apresenta réplicas nem incerteza expandida por linha. Os dados brutos estão disponíveis somente mediante solicitação ao autor; nenhuma solicitação enviada. A ausência não equivale a zero nem permite interpolação. Não usar como pressão ou força recomendada.

**Cukla et al. (2025)** — [DOI 10.3390/s25185782](https://doi.org/10.3390/s25185782), [artigo original](https://www.mdpi.com/1424-8220/25/18/5782). Fin Ray para manipulação civil: tabela 1, 15 pares **medidos** de força e deslocamento em bancada com célula de carga hemisférica e paquímetro. A comparação FEM é registrada separadamente, não confundida com observação. Três deslocamentos medidos durante manuseio de ovos e inspeção visual sem ruptura reportada; não se conhece a força no ovo. As médias calculadas são 52,6587 N para a força na célula de carga e 26,7500 mm para deslocamento da bancada; SD amostrais 0,8402 N e 0,3349 mm. Não representam força em um ovo, outra peça ou pessoa. A fonte publicou SD 0,8117 N e 0,3235 mm: ambos correspondem ao denominador populacional n, não n−1. O deslocamento médio publicado 26,76 mm difere em 0,01 mm do recalculado; a coluna de erro percentual publicada tem média recalculada de 7,4747%, não 7,14%. Marcadas como divergências de resumo, não alteradas. Os três deslocamentos no ovo dão média 14,3 mm e SD amostral 0,9539 mm; nenhuma estatística generalizável com n=3. O comparador FEM repete o mesmo resultado e não fornece 15 predições independentes, nem validação física do modelo ativo.

**Keramati et al. (2026)** — [DOI 10.3390/act15060320](https://doi.org/10.3390/act15060320), [artigo original](https://www.mdpi.com/2076-0825/15/6/320). Estrutura inspirada em origami, compressão passiva sem pressão aplicada. Texto relata RMSE de modelo 0,14 N e máximo de força aproximado de 1,6 N; razão 8,75% é somente comparação descritiva, não erro relativo de todas as observações, nem validação independente. Três repetições descritas para ensaios direcionais; não recuperamos seus pontos individuais. A fonte relata modos de deformação por instabilidade. Não copiar geometria, tolerância, dimensões ou modelo de ajuste.

**Cabo/passivo, fonte negativa:** [DOI 10.3390/electronics15040848](https://doi.org/10.3390/electronics15040848) — demonstrador de preensão delicada composto por dedos flexíveis com transmissão por cabos. A própria publicação declara que o sensor foi escolhido como demonstração, não para força quantitativa precisa; sinal em unidades arbitrárias. **HOLD:** zero valores de força em N extraídos ou convertidos, sem inferir limites seguros.

## Datasets abertos pendentes

- Joshi e Paik, [10.5281/zenodo.3627901](https://zenodo.org/records/3627901), CC BY 4.0, três arquivos de dados medidos declarados, MD5 fornecidos pelo próprio depósito. Computador cloud desconectado; não houve obtenção dos bytes, validação do MD5 ou abertura dos CSV. Zero amostras ingeridas.
- Białek, [10.18150/2ZXUYC](https://doi.org/10.18150/2ZXUYC), CC BY 4.0, dados de bancada de deformação de almofada, deslocamento e força. Apenas metadados da fonte conferidos, arquivos não baixados. Zero amostras ingeridas.

## Pacote de conhecimento

- [Dataset e contrato de grafo](soft-civil-data-r1.json) SHA256 `513a7bb6c45ecb535c1d6e007c4f8aa9a7a354e9c5fae4041f1045641a46b780`.
- [QA independente em JavaScript](soft-civil-qa-r1.json): fatorial de fonte conferido, nulos não confundidos com zero; média, SD populacional e amostral recalculados; discrepâncias preservadas. Hash do JSON próprio, não byte original.

## Roteiro documental de desenvolvimento

1. Caracterizar cada projeto exclusivamente como hipótese civil: objetivo, geometria alvo, material e ensaio correspondente. Separar cabos, deformação passiva, atrito, movimento e contato sem inferir que tenham comportamento equivalente.
2. Catalogar o vínculo das medidas a aparato, condição, estado da medição e unidade; manter incerteza ausente como nulo; separar cálculo/simulação e medidas. Um grafo que não possui evidência de dado local deve devolver `INDETERMINATE`.
3. Registrar limites/origem de cada fonte e o que pode ser consultado documentalmente. Exigir evidência da geometria real e comparação independente antes de qualquer discussão de homologação. Não assumir que os dados de fruta, ovo, bancada, sensor não calibrado ou estrutura de origami representem a mesma força, escala, material ou trajetória. Não usar os números das fontes como especificações de fabricação ou instruções operacionais.
4. Respectivos estados de revisão: CAD/visual não prova integridade; dados de bancada não certificam aplicação; valores em a.u. não são força; modelo ajustado e caso não medido não são confirmação; manter HOLD até obtenção de fonte e evidência elegível.

Nenhuma alteração em DADOS, projeto, computador Windows, robôs ou hardware. Nenhuma prescrição ou instrução de construção.
