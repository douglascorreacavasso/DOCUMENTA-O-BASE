# CROMAVÉU — Rodada 09: Ciência de cores, contraste, composição e acessibilidade

Respeitar neon/efeito de vidro e janela própria. Validar contraste no fundo composto efetivo, texto e ícones/estados necessários; preservar preferências declaradas, hierarquia semântica e não inferir perfil pessoal por cores.

Critérios planejados, não resultados de testes. A URL comum a mais de um projeto conta uma vez.

## 09-CONTRAST — [WCAG 2.2 SC 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum)
- **Origem:** W3C WAI; explicação do critério AA. **Acesso:** página oficial consultada. **Direitos:** documento W3C; termos próprios; síntese sem reprodução de exemplos.
- **Observação documentada:** Legibilidade depende de luminância relativa da combinação texto/fundo. Critério AA: texto comum 4,5:1, grande 3:1, com exceções definidas. Não é medição de beleza.
- **Aplicação proposta:** CROMAVÉU: preservar estética neon/vidro, medir texto sobre fundo composto real; FOTON: distinguir contraste semântico do contraste de imagem.
- **Critério independente a executar:** Oráculo luminância calcula preto/branco 21:1 e mesmo tom 1:1; falha 4,49 não arredonda para aprovação; textos sobre 12 fundos possíveis passam no pior caso ou retornam indeterminado.
- **ID:** `source:d64a389cff62c17bdc50de46` · conceito `concept:r09:contrast`.

## 09-NONTEXT — [WCAG 2.2 SC 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast)
- **Origem:** W3C WAI; explicação do critério AA. **Acesso:** página oficial consultada. **Direitos:** documento W3C; síntese; sem reproduzir ilustrações.
- **Observação documentada:** Controles e gráficos essenciais devem ter sinal distinguível de cores adjacentes, em geral razão mínima de 3:1, ressalvadas exceções. Estados e foco exigem verificar contexto.
- **Aplicação proposta:** CROMAVÉU: auditoria de ícones, contornos, foco e estados em superfícies translúcidas; não impor regra de texto a decoração inessencial.
- **Critério independente a executar:** Fixture botão ativo/inativo/focus: classificar elementos essenciais, medir fronteiras relevantes no fundo efetivo; contraste de ícone isolado não prova foco.
- **ID:** `source:71f13849b310ab3b2af94fa3` · conceito `concept:r09:nontext`.

## 09-USECOLOR — [WCAG 2.2 SC 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color)
- **Origem:** W3C WAI; explicação do critério A. **Acesso:** página oficial consultada. **Direitos:** documento W3C; síntese.
- **Observação documentada:** Cor não deve ser a via única de sinalizar estado, ação ou informação; forma e texto são redundâncias úteis.
- **Aplicação proposta:** Manter paleta neon mas rotular estado com ícone e etiqueta, sobretudo BIM/RIP/PLAYER; cruzar motricidade visual sem depender de verde/vermelho.
- **Critério independente a executar:** Apresentar 8 estados de teste em monocromia: todos identificáveis por etiqueta/forma; mudança de matiz não altera significado, status ou decisão.
- **ID:** `source:187d4d23f1181247b24d0036` · conceito `concept:r09:usecolor`.

## 09-CSS4 — [CSS Color Module Level 4 — CRD 01/12/2026](https://www.w3.org/TR/2026/CRD-css-color-4-20261201/)
- **Origem:** W3C CSS WG; rascunho candidato versionado. **Acesso:** página oficial consultada. **Direitos:** termos W3C; recomendações do rascunho não implicam suporte de navegador; sem copiar pseudocódigo.
- **Observação documentada:** Conversão/espaço de mistura e mapeamento de gamut são operações distintas; o rascunho descreve alternativas de redução de chroma em OkLCh.
- **Aplicação proposta:** CROMAVÉU/FOTON: definir espaço de entrada, branco, interpolação, destino, política de gamut e versão da receita; fallback sRGB validado em renderizador real.
- **Critério independente a executar:** Parâmetros conhecidos: roundtrip sRGB→linear→sRGB com erro ≤ 1/255 por canal; amostras fora do gamut nunca truncadas sem aviso; comparar políticas por diferença mensurada e revisão.
- **ID:** `source:a7e744f1123baeee143ec5a1` · conceito `concept:r09:css4`.

## 09-ALPHA — [Compositing and Blending Level 1](https://www.w3.org/TR/compositing-1/)
- **Origem:** W3C CSS WG; especificação formal. **Acesso:** página oficial consultada. **Direitos:** termos W3C; resumo e fórmulas próprias, sem código.
- **Observação documentada:** Composição considera cor, cobertura alpha, backdrop e grupos. Mistura e operador de composição são conceitos distintos; isolamento pode mudar comportamento.
- **Aplicação proposta:** FOTON: motor alpha com espaço de cálculo explicitado e separação de máscara/efeito; CROMAVÉU: contraste de vidro após composição, não só token hex.
- **Critério independente a executar:** RGBA sintéticos alfa 0; 0,25; 0,5; 1 sobre fundos; transparência e origem preservadas conforme operação; testar grupo normal versus isolado com oráculo matemático independente.
- **ID:** `source:7858a6023d8c31fb7037d43f` · conceito `concept:r09:alpha`.

## 09-ICC — [Introduction to the ICC profile format](https://www.color.org/iccprofile/)
- **Origem:** International Color Consortium; explicação principal de especificação. **Acesso:** página oficial consultada. **Direitos:** condições ICC; não redistribuir perfis ou tabelas.
- **Observação documentada:** Perfis descrevem transformações entre dispositivo e conexão independente, com intenção de renderização; valores RGB iguais não significam a mesma cor sem contexto.
- **Aplicação proposta:** FOTON: registrar perfil do ativo, destino, intenção, identificação SHA; perfil desconhecido deve ser marcado, sem atribuir automaticamente calibração; export preservar ou converter com consentimento.
- **Critério independente a executar:** Fixture de duas codificações próprias e perfil explícito: verificação de ida/volta e faixa, comparação por espaço comum; entrada sem perfil gera aviso, não falsa garantia de cor.
- **ID:** `source:40e0023a240495b9c60fe19a` · conceito `concept:r09:icc`.

## 09-DELTAE — [CIEDE2000 implementation notes and supplementary data](https://www.hajim.rochester.edu/ece/sites/gsharma/ciede2000/)
- **Origem:** Gaurav Sharma e coautores; página de referência da University of Rochester. **Acesso:** página oficial consultada. **Direitos:** dados e código ligados têm condições próprias; só referência, nenhum dataset copiado.
- **Observação documentada:** Página oferece pares CIELAB e distâncias esperadas para teste da fórmula; artigo identifica casos em que exemplos simples não bastam.
- **Aplicação proposta:** FOTON/MOTRIZ: avaliar implementação contra oráculo publicado só após verificar direitos de uso, separar ΔE de contraste textual; priorizar testes de hue e extremos.
- **Critério independente a executar:** Comparar cálculo com vetores de validação autorizados e casos sintéticos: ΔE(a,a)=0, simetria, resultado finito, erro absoluto ≤ 1e-4 em vetores publicados. Nenhuma alegação perceptiva universal.
- **ID:** `source:52ac3ac8370aab93d31a5a2b` · conceito `concept:r09:deltae`.

## 09-OKLAB — [A perceptual color space for image processing](https://bottosson.github.io/posts/oklab/)
- **Origem:** Björn Ottosson, autor do Oklab, 2020. **Acesso:** página oficial consultada. **Direitos:** post autoral; licença não verificada; nenhuma matriz/código copiado.
- **Observação documentada:** Oklab foi proposto para desacoplar aproximadamente claridade, chroma e matiz em operações de imagem; uniformidade é aproximação, não lei perceptiva total.
- **Aplicação proposta:** FOTON: alternativa de ajuste de chroma com controle de claridade; CROMAVÉU: ordenar variações de acento com base em espaço perceptivo, seguido do teste WCAG real.
- **Critério independente a executar:** Gradiente de 17 pontos: medir monotonicidade aproximada de L e deriva de matiz em cromáticos, não exigir matiz quando chroma ~0; comparar com HSL/sRGB sem mudar o tema original.
- **ID:** `source:c726ac947ac0ea2db296a2ae` · conceito `concept:r09:oklab`.

## 09-PALETTE — [Color scheme types](https://colorbrewer2.org/learnmore/schemes_full.html)
- **Origem:** ColorBrewer, Cynthia Brewer e colaboradores; guia de esquemas. **Acesso:** página oficial consultada. **Direitos:** licença dos esquemas não verificada; não copiar valores de paletas.
- **Observação documentada:** Esquemas sequenciais expressam ordenação, divergentes ressaltam centro semântico, qualitativos distinguem classes sem magnitude implícita.
- **Aplicação proposta:** CROMAVÉU: criar paletas próprias por função semântica em vez de usar cor arbitrária; separar dados ordinais de categorias. FOTON: diagnóstico de função cromática opcional.
- **Critério independente a executar:** Fixture mapas/legenda: escalas sequenciais têm luminância monotônica; divisória divergente no zero real; categorias não codificam ordem falsa; verificação de contraste e rótulos.
- **ID:** `source:386292c81c61c8917463efde` · conceito `concept:r09:palette`.

## 09-COLORPREF — [An ecological valence theory of human color preference](https://pmc.ncbi.nlm.nih.gov/articles/PMC2889342/)
- **Origem:** Palmer & Schloss, PNAS 2010 DOI 10.1073/pnas.0906172107; texto dos autores no PMC. **Acesso:** artigo original consultado. **Direitos:** direitos conforme artigo; não copiar gráficos, participantes ou dados.
- **Observação documentada:** Experimentos associam preferências cromáticas às associações afetivas de objetos; evidência contextual, não prova que uma cor induz um estado universal.
- **Aplicação proposta:** CROMAVÉU: preferências declaradas e contexto do produto devem sobrepor heurística de psicologia da cor; não inferir personalidade, saúde ou afeto individual pelo tom.
- **Critério independente a executar:** Em laboratório futuro, escolher entre 6 paletas próprias anonimamente/voluntariamente, dividir por contexto; avaliar preferência observada sem inferir características pessoais. Sem dados reais nesta rodada.
- **ID:** `source:0eb242fe027234b8cac82c37` · conceito `concept:r09:colorpref`.

## 09-COMPOSITION — [Aesthetic preference for spatial composition in multiobject pictures](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485813/)
- **Origem:** Leyssen et al., 2012, publicação original no PMC. **Acesso:** trecho indexado primário; leitura integral não confirmada. **Direitos:** direitos conforme artigo; síntese, sem imagens nem dados.
- **Observação documentada:** Experimentos com composições mostraram associação entre proximidade de objetos relacionados e direção para dentro do quadro; evidência de equilíbrio simples foi fraca/não uniforme.
- **Aplicação proposta:** CROMAVÉU/MOTRIZ COMPOSIÇÃO: função de objetivo inclui agrupamento semântico, margens, densidade e fluxo de leitura; não transformar regra dos terços/equilíbrio em critério absoluto.
- **Critério independente a executar:** 12 layouts próprios com relações e prioridades declaradas: avaliar proximidade de relacionados, interseções e foco, comparar com referência e preferências voluntárias; separar geometria objetiva de nota estética.
- **ID:** `source:a29b35113360191e43ff524a` · conceito `concept:r09:composition`.

## 09-CVD — [A physiologically-based model for simulation of color vision deficiency](https://pubmed.ncbi.nlm.nih.gov/19834201/)
- **Origem:** Machado, Oliveira, Fernandes; IEEE TVCG 2009 DOI 10.1109/TVCG.2009.113; resumo original indexado. **Acesso:** resumo primário consultado. **Direitos:** direitos dos autores/editora; matrizes/modelo não copiados; consulta ao resumo.
- **Observação documentada:** Modelo fisiológico de simulação de percepção cromática foi avaliado experimentalmente. Simulação é auxílio de projeto, não diagnóstico nem substituto para testes de acessibilidade.
- **Aplicação proposta:** CROMAVÉU/FOTON: oferecer preview simulatório como análise adicional, nunca inferir saúde; contrastes e rótulos verificados independentemente.
- **Critério independente a executar:** Fixture de estado vermelho/verde e de cores próximas: simulação deve alertar possível confusão; rótulo permanece distinguível em todos os modos. Testar acessibilidade real com critérios WCAG, não usar essa simulação como aprovação clínica.
- **ID:** `source:63067836da3eaf245bf5928b` · conceito `concept:r09:cvd`.
