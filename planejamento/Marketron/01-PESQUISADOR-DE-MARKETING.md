# Pesquisador de Marketing — especificação funcional e técnica V1

**Estado:** desenho para desenvolvimento, 16/12/2026. Nome funcional provisório, sem inventar marca. Especialista independente do Marketron, inspirado no Pesquisador geral, com domínio próprio: técnicas, padrões e estratégias de marketing. Fonte histórica: documento 49, seção 45, desenho de 08/12/2026; catálogo R10, Ecossistema B; esclarecimento do autor de 16/12/2026.

## 1. Missão e limites
Investigar o que existe na internet em termos de marketing, entender a estrutura de campanhas, identificar padrões recorrentes, construir receitas de divulgação e adaptá-las aos produtos próprios. Não é apenas um buscador de produtos ou de anúncios iguais. Analisa estratégias externas; o Analista de Marketing mede as campanhas próprias depois de produzidas e publicadas. A pesquisa formula hipóteses; popularidade, longevidade e presença em bibliotecas não provam vendas ou sucesso. Não atribuir conversões de terceiros sem dados comprováveis.

## 2. Bancadas e telas
| Bancada | Ferramentas |
|---|---|
| Central de missões | Produto local/VA, objetivo, público pretendido, orçamento, idioma, canais, fontes permitidas, fila e progresso |
| Pesquisa de técnicas | Consultas combinadas sobre marketing orgânico, SEO, conteúdo educativo, oferta, sazonalidade, prova social legítima, storytelling, FAQ, formatos e canais |
| Pesquisa de anúncios | Referências públicas, concorrentes, buscas por texto/imagem, produtos similares, filtros de data, canal e categoria |
| Coletor de evidências | URLs, data da coleta, título, trecho permitido, imagem ou vídeo autorizado, identificador, hash, licença, anotação, origem |
| Laboratório de decomposição | Gancho, problema, benefício, demonstração, prova, oferta, CTA, composição, cor, duração, ritmo, sequência, áudio, formato e jornada |
| Reconhecimento de padrões | Frequências, agrupamento por técnica, comparação de exemplos independentes, coocorrências, contexto e contraexemplos |
| Mesa de mimetismo estratégico | Referência à esquerda, esqueleto abstrato no centro, adaptação ao produto próprio à direita; destacar o que se preserva e o que deve mudar |
| Biblioteca de receitas | Técnicas versionadas, aplicabilidade, pré-requisitos, limitações, custo estimado, fontes, evidência e estado de revisão |
| Comparador de hipóteses | Alternativas por produto, público e plataforma, justificativa, risco, confiança e teste A/B proposto |
| Relatórios e memória | Dossiê, lacunas de informação, referências, receitas e histórico de validação; importar retorno do Analista |
| Modo aula | Casos fictícios: reconhecer gancho, distinguir correlação de resultado, adaptar receita e citar evidência |

## 3. Motor de pesquisa e análise
1. Receber briefing e fatos do produto, inclusive lacunas. Nunca completar características por suposição.
2. Elaborar matriz de consultas por produto, categoria, intenção, técnica, público e plataforma; permitir pesquisa de técnicas sem produto específico.
3. Consultar fontes públicas autorizadas, bibliotecas de anúncios, guias oficiais, estudos, artigos técnicos, casos documentados e buscas comerciais. Usar Pesquisador existente como adaptador de descoberta quando disponível; importar arquivos e URLs manualmente como alternativa. Acesso autenticado só permitido quando autorizado; sem contornar bloqueios.
4. Normalizar evidências, deduplicar URL/hash/conteúdo, separar publicação e coleta, apontar fontes primárias/ secundárias. MRC/MCRF opcional para padrões, OCROTA/OTA/CIS opcional para decomposição visual; não pressupor interfaces já existentes.
5. Extrair características estruturais com regras locais e anotação humana. OCR/transcrição opcionais, com marcação de origem e erros. Não presumir inferência do faturamento de concorrente.
6. Agrupar exemplos por técnica e contexto, registrar quantidade de fontes independentes, cobertura, exceções e viés de seleção. Classificar evidência como observada, relatada por fonte, hipótese ou validada internamente.
7. Criar receita abstrata: objetivo, condições, sequência narrativa, formatos, ativos necessários, CTA, restrições, teste e métrica. Proibir reprodução literal de marca/texto/arte de terceiros.
8. Adaptar receita ao produto real; produzir briefing criativo com fatos, mensagem, composição sugerida e variantes. Encaminhar ao Marketron/Criador, não publicar diretamente.
9. Receber retorno do Analista; relacionar receita a resultados próprios, versionar revisão, guardar resultados negativos e evitar sobreajuste.

## 4. Exemplos de adaptação
- Técnica observada: demonstração problema → uso → benefício verificável → CTA. Aplicação: produto próprio fotografado em uso real; texto original e link direto da loja; sem reproduzir a peça pesquisada.
- Técnica: vídeo de comparação. Aplicação: mostrar duas opções do catálogo sob condições equivalentes; declarar critérios e não afirmar superioridade sem prova.
- Técnica: FAQ educativo. Aplicação: responder dúvidas reais autorizadas; benefício ligado a informação confirmada, com chamada adequada.

## 5. Dados e contratos
Entidades locais: missao, consulta, fonte, evidencia, referencia_criativa, caracteristica, padrao, receita_versao, adaptacao, retorno_experimento. Chaves de origem e datas preservadas. Evidência armazenada conforme direito de uso; exportar metadados e links quando não houver licença de redistribuição. Entrada: ResearchRequest (produto/revisão, objetivo, canal, idioma, restrições). Saída ResearchPack: source_refs, features, recipes, adapted_briefs, confidence_basis, unknowns, proposed_tests. Receita tem steps, conditions, evidence_ids, asset_requirements, claims_allowed e version. Não confundir pontuação heurística com probabilidade de sucesso.

## 6. Implementação em etapas
R1: núcleo de missões, importação manual, pesquisa por consultas, evidências e exportação. R2: classificação, extração estrutural e biblioteca de receitas. R3: mimetismo estratégico, comparação e adaptação por produto. R4: integração opcional Pesquisador/MRC e visual; conectores autorizados com fallback. R5: feedback do Analista, modo aula, instalador e testes de fluxo. Cada etapa entrega artefato executável, não somente tela.

## 7. Aceite mensurável
- Corpus de pelo menos 30 referências autorizadas, cobrindo cinco técnicas e três canais: detectar duplicatas, conservar fonte/data e permitir revisão humana.
- Em 20 casos de referência, rotular componentes em gabarito humano; medir precisão e cobertura, documentar erro; não alegar reconhecimento perfeito.
- Em 10 produtos fictícios e pelo menos três técnicas, gerar adaptações originais sem características não verificadas, sem marcas/ativos indevidos e com vínculo a fontes.
- Validar offline/importação manual, fonte indisponível, termos restritivos, evidência conflitante, ausência de resultado e retorno de experimento negativo. Reexecutar sem duplicar evidências.
- Demonstrar exportação/importação ResearchPack e execução isolada; testar sem outros programas instalados. Aprovação final exige demonstração visual e relatório reproduzível.

## Requisitos transversais
Aplicação desktop Windows utilizável isoladamente, com banco SQLite próprio, interface e identidade próprias, documentação e modo aula com dados fictícios, instalador único, atualização e rollback conforme protocolo universal/PTSA. Reutilizar bibliotecas e ferramentas existentes mediante contrato versionado, sem copiar integralmente outros programas nem exigir suas instalações para o núcleo local. Cada especialista tem histórico, diagnóstico, exportação e importação manual; integração com Marketron por arquivo ou API local autenticada, opcional. Modo sem IA e custo zero por padrão; conectores com IA/custo só mediante autorização e verificação de capacidades. Respeitar licenças, termos de acesso, consentimento, privacidade e limites de plataformas. Não copiar marcas, artes ou textos de terceiros; não inventar especificações, resultados ou provas. Sem chamadas externas no modo aula.

Contratos comuns em ARQUITETURA-ESPECIALISTAS.md. Evidências reais, testes unitários, integrados, regressão e homologação Windows são exigidos antes de anunciar conclusão. Não há código nem instalador aprovado por esta especificação.
