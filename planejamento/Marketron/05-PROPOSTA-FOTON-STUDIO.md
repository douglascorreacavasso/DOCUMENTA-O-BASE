# FOTON Studio — proposta de editor de imagens e laboratório de efeitos

16/12/2026. Nome provisório sugerido: FOTON Studio; repositório recomendado: FOTON-Studio. Nova aplicação transversal opcional, ainda não aprovada como produto oficial. Não se confunde com os quatro especialistas do Marketron. Objetivo: edição de imagens, composição, efeitos e automação clássica, com aprendizagem por receitas e otimização matemática, sem IA generativa ou rede neural obrigatória.

## Fronteiras
IMAGINE: criação de imagens; FOTON: transformação, composição, edição e reprodução de efeitos sobre imagens existentes; Criador de Conteúdo: briefing, anúncio e integração dos ativos com campanha; CIS: auditoria e correção de defeitos conforme suas capacidades reais; OTA/OCROTA/VOTRA: percepção, geometria e profundidade quando disponíveis; MRC/MRCF: padrões e análise opcionais, sem invocar modelos neurais no modo estrito. ORIGAMI, ARTEZAO, Studio Games, PLAYER, XODÓ, VID&A, VA e MYSITE são possíveis consumidores, não dependências.

## Referência funcional e implementação original
Documentação oficial Adobe consultada em 16/12/2026: página de novidades lista 28.1 e nota 28.0.1; notas de versão de 08/12 registram 28.0.1. Benchmarkar ferramentas e comportamento, sem copiar código, ícones, marca, ativos ou layout proprietário. Referências: https://helpx.adobe.com/photoshop/desktop/whats-new/whats-new-in-adobe-photoshop-on-desktop.html ; https://helpx.adobe.com/photoshop/desktop/whats-new/photoshop-on-desktop-release-notes.html ; https://helpx.adobe.com/photoshop/desktop/effects-filters/smart-filters/apply-and-manage-smart-filters.html ; https://helpx.adobe.com/photoshop/desktop/automate-tasks/automation-settings-and-presets/actions-overview.html ; https://helpx.adobe.com/photoshop/desktop/automate-tasks/process-a-batch-of-files/batch-process-files.html . Usar edição não destrutiva, ações, filtros inteligentes, comparação e processamento em lote como referência, sem presumir paridade com funções generativas.

## Bancadas
1. Editor profissional: camadas raster/texto/vetor, máscaras, seleções, mesclagem, ajustes, histórico e transformação.
2. Cor e fotografia: curvas, níveis, exposição, balanço de branco, HSL, LUT, histogramas, gerenciamento ICC.
3. Efeitos: blur, nitidez, grão, vinheta, glow, sombras, relevo, distorção, aberração cromática, texturas procedurais.
4. Restauração clássica: remoção de ruído, poeira, correção de perspectiva, manchas, clone e inpainting clássico com limites.
5. Iluminação: máscaras, gradientes e luz simulada; profundidade estimada quando houver fonte compatível; não prometer reconstrução de luz 3D exata por foto.
6. Mesa de mimetismo: par original/referência autorizado, alinhamento, regiões e comparação em múltiplas escalas, ajuste de operadores existentes.
7. Laboratório de efeitos: editor de grafo de operações tipadas, combinação de filtros, faixas de parâmetros, busca multiescala e avaliação.
8. Biblioteca de receitas: grafo versionado, parâmetros, exemplos, licença, métricas, falhas, compatibilidade e reversão.
9. Automação: gravar ações, regras por características mensuráveis (exposição, contraste, histograma), fila em lote, prévia, cancelamento, manifestos e saídas separadas.
10. Controle de qualidade: antes/depois, mapa de diferença, PSNR/SSIM quando alinhamento e referência são apropriados, cor, halos, recortes, alpha e inspeção humana.
11. Integrações: CLI/arquivos/API loopback autenticada para aplicar receitas sem abrir UI; nenhuma dependência obrigatória de outros projetos.
12. Modo aula: exemplos fictícios/licenciados, efeitos passo a passo, comparação e restauração.

## Como aprende sem IA
Aprendizado operacional = ajuste de parâmetros por otimização numérica, registro de ações, busca de combinações com operadores predefinidos, heurísticas e seleção de receitas por condições medidas. Não usar rede neural, LLM, difusão ou chamada a modelo generativo no núcleo. A partir de pares antes/depois alinhados, testar curvas, LUTs, convoluções, máscaras, operações locais e grafos de filtros; minimizar erro de cor/estrutura com penalidade de complexidade; separar pares de calibração e validação, guardar casos negativos e rejeitar alterações que degradem regiões protegidas. Uma referência final sem original não identifica unicamente a operação; mostrar hipóteses e incerteza. Não alegar capacidade de aprender qualquer efeito, nem reproduzir geração semântica por matemática clássica.

## Arquitetura e etapas
Núcleo CPU com NumPy, Pillow e OpenCV após conferência de licenças; aceleração opcional por backend verificado. Pipeline de cor linear e precisão adequada, tiles para imagens grandes, caches por hash, arquivo de projeto não destrutivo. Interface desktop própria. Banco local: ativos, projetos, versões, grafos, operadores, parâmetros, calibrações, validações, execuções, avaliações e decisões. Contrato EffectJob/EffectResult: source hash, recipe version, parâmetros, máscara, perfil de cor, formato, saída, hash, avisos e métricas; saída nunca sobrescreve original por padrão. Windows e instalador único, app.ico próprio, modo aula e testes limpos conforme protocolo universal. Etapas: F1 editor e filtros base; F2 camadas/máscaras e grafo; F3 mimetismo por pares e otimização; F4 lote adaptativo e biblioteca; F5 conectores e integração; F6 benchmark, documentação, homologação e release. Metas: precisão, tempo, memória, reversibilidade e fidelidade por classe de efeitos; comparar contra ferramentas de referência em corpus autorizado, sem declarar superioridade antes de medição. Proposta de identidade: prisma luminoso com três feixes RGB, azul-noite e âmbar/ciano; ícone definitivo pendente.

## Estado
Somente proposta registrada. Repositório, implementação, ícone final e integração dependem da decisão do autor. Não bloquear desenvolvimento dos quatro especialistas por esta proposta; FOTON, se aprovado, será auxiliar opcional reutilizável.
