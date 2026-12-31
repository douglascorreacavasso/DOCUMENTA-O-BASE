# ROBOFICINA — evidência R3: folgas e artefato multigeométrico civil

**Status:** referência documental candidata, não aplicação, calibração, recomendação, nem aprovação de peças reais. Não há alteração em software, robôs, desenhos ou dados ativos.

## Fonte 1: observações de folga em corpos de prova

Anghel D.-C., Iordache D. M., Rizea A. D., Stanescu N.-D. (2021), [DOI 10.3390/pr9060925](https://doi.org/10.3390/pr9060925), [artigo original](https://www.mdpi.com/2227-9717/9/6/925), CC BY 4.0. Leitura efetiva de todas as 27 linhas da tabela 3. Z-ABS, Zortrax M200, medição CMM em quatro direções e média após repetições; número exato de repetições direcionais desconhecido, não fabricar. A precisão declarada para folga é 0,01 mm, distinta da exatidão nominal da CMM; incerteza expandida não relatada. Nenhum ensaio de força/carga ou resistência de junta inferido.

O texto relata plano de 27 experimentos, porém a tabela contém **9 condições distintas × 3 amostras/repetições por condição** e 18 das 27 combinações fatoriais possíveis não aparecem. A separação por condição é fundamental para impedir que membros do mesmo grupo se misturem entre referência e holdout. Foram feitos 9 splits de 24/3 sem sobreposição, controle descritivo apenas, sem modelo preditivo. As 27 discrepâncias absolutas relativas (ARC) recalculadas concordam com os valores arredondados publicados. Desvio da folga observada em relação à nominal: -0,33 a -0,03 mm, média absoluta 0,18333 mm; SD amostral dentro dos tripletos entre 0,00577 e 0,03606 mm. Esses dados são específicos desta fonte, não um intervalo de folga recomendado. Não reproduzimos otimização nem extrapolamos.

## Fonte 2: artefato multigeométrico

Al-Ahmari A. M., Alatefi M., Ameen W. (2025), [DOI 10.3390/pr13123825](https://doi.org/10.3390/pr13123825), [artigo original](https://www.mdpi.com/2227-9717/13/12/3825), CC BY 4.0. Artefato de referência de Moylan com características laterais e diferentes geometrias; 30 corpos FDM ABS de uma configuração industrial, impressão unitária, CMM ponte, três medições por característica, diâmetros com pelo menos seis pontos. Tabela 8: sete características por fonte; dados reais agregados de média, SD, mínima, máxima e assimetria. Tabela 2 fornece nominais. Os atributos geométricos pertencem aos mesmos corpos e as três leituras são repetições técnicas, não novos corpos. Subconjuntos não FDM excluídos para evitar misturar processos. Suplemento bruto anunciado [aqui](https://www.mdpi.com/article/10.3390/pr13123825/s1) retornou HTTP 403 no cloud, portanto **zero registros individuais**, sem hash de arquivo bruto inventado.

| Característica | Desvio médio observado − nominal (mm) | SE aproximado da média (mm) |
|---|---:|---:|
| Pino X | +0,003 | 0,00858 |
| Pino Y | +0,016 | 0,00730 |
| Furo X | -0,028 | 0,00676 |
| Furo Y | -0,073 | 0,00803 |
| Furo lateral | -0,148 | 0,00511 |
| Largura quadrado lateral | -0,086 | 0,00584 |
| Altura quadrado lateral | -0,082 | 0,00475 |

As sete médias ficam entre mínimo e máximo publicados; SE = SD / √30 é descrição aproximada, não incerteza metrológica expandida, intervalo de predição ou autorização para ajustar compensação. Não permitem reconstruir as 210 observações por característica sem dados individuais. Geometria/posição das feições e processo devem permanecer como contexto; não se substitui ensaio em peça própria.

## Pacote

- [Dataset e contrato de grafo R3](fdm-fit-geometry-data-r3.json) — SHA256 `21b7216934e975d32b181f7d8edc96bd321bdc39c90d44c23fb8cb50e71e7e69`. Valores factuais extraídos, fontes e licenças explícitas, limites nulos quando desconhecidos. Hash é do nosso JSON, não dos originais.
- [QA independente Python](fdm-fit-geometry-qa-r3.json) — 27/27 ARC, 9/9 splits por condição, 7/7 geometria; nenhum preditor/otimizador construído. Entrada fonte 1 são valores de tabela por amostra, fonte 2 são agregados por característica.
- Grafo proposto: fonte → restrições de método/processo → condição/feição → observação ou agregado. Bloquear uso em condições não observadas, carga ausente, forma/alvo diferente ou incerteza não documentada. Marca `candidate_documentary_only` e physical_approval false. Dados não equivalem a parâmetros recomendados, não há uso em projeto específico.

Licenças: ambas CC BY 4.0, [texto](https://creativecommons.org/licenses/by/4.0/); atribuição acima. Organização e controles são próprios, sem copiar imagens, códigos, geometria protegida ou suplemento indisponível.
