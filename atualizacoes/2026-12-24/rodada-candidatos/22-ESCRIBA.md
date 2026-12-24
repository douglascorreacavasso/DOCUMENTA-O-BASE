# ESCRIBA — revisão 24/12/2026

**Estado técnico:** R1 recorte guiado aprovado; R2 escrita livre reprovado.

- Documento anterior: [22 - ESCRIBA.docx](../../../22%20-%20ESCRIBA.docx) (Word preservado integralmente)
- Companheiro Markdown existente: [22 - ESCRIBA.md](../../2026-12-15/revisao-integral/22%20-%20ESCRIBA.md) (referência de continuidade).

## Resultados e evidências
R1: corpus privado 1.780 quadros históricos (não páginas), 35 fotos, 28 faces completas candidatas, 4 duplicatas e 3 detalhes, 54.301 componentes pendentes. Triagem 35 recibos no laboratório candidato; 57 regiões auditadas profundamente em 11 capturas (21 claras, 34 incertas, 2 controles), 22.398 IDs dos quais 21.854 fora de ROI. Não somar filas sobrepostas. ESCRIBA nativo e OCROTA real executados; ferramenta separada AutoCrop não localizada. Baseline 0/19 + 0/2; grade explícita 14/14 fit e 2/2 reserva, nenhuma leitura semântica. R2 quatro páginas novas: 4/10 vs 0/10 em reserva, omissões 7→0, fusões/fragmentação 3→4, diagrama 89→0; gate 80% reprovado e não aplicado às 28 faces. Recorrência de 41 formas/665 pares entre faces, zero match no limiar exploratório, sem calibração de probabilidade. Corpus 1.358→1.059 sequências únicas, duas hipóteses de pares não repetidas na reserva; não inventar frase/tradução. 
[Código R1/R2 publicado](https://github.com/douglascorreacavasso/ESCRIBA/commit/98cff40ffd24e5ed600f067baf83cc5e5015966c), readback 4/4 byte-idêntico. R1 ZIP privado sem pixels SHA 851a93ca76425a8db69302474a76faca51b68727bcf5c5b6213f807a390905c1; R2 SHA 786aa1b4c9a79ab0d884ebe19c6eea3ea9e95a1f8d65b7becdc3e0b0a4905a7a. Original, PTS, instalação e aprendizado intactos. 
[Livro 3D R14 histórico](https://github.com/douglascorreacavasso/ESCRIBA/commit/973eb603d05f9b0ad2a6de52f28994b24ebdbc7a), R15 contato virtual (45 testes anteriores); limites de espessura/eixos/tolerância são validade de modelo, não trava de criatividade. Resumo três nomes com total explícito, matriz completa preservada. Manuscrito livre e física real não homologados.

## Regra de promoção
Experimentos e candidatos não equivalem a versão estável, instalação, produto aprovado ou autorização externa. Preservar originais, grafo, aprendizado e negativos; avaliar com prova real e aval explícito antes de promoção. Códigos sem confirmação de commit específico nesta revisão permanecem pendentes de publicação verificada. Pacotes privados permanecem privados; não publicar mídias, chaves ou logs sensíveis.

[Índice da rodada](README.md) · [Princípio de exploração e governança](GOVERNANCA-APRENDIZADO.md).
