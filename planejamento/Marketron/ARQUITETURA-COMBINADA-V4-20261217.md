# Arquitetura combinada V4 — 17/12/2026
**Autor e direção:** Douglas Corrêa Cavasso. **Estado:** projeto de arquitetura para revisão antes de integrar; não homologação. Esta revisão complementa as especificações anteriores e os cinco catálogos V3 (83 entradas, incluindo compartilhamentos). A correção do autor de 17/12 prevalece sobre o escopo estreito das fundações. Marketron aprovado: preservar interface, 21 motores e fluxos atuais. Nenhuma substituição, fork, instalação ou envio externo nesta rodada.
Normas: [Protocolo universal, 25 capítulos e Anexo A](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/main/PROTOCOLO.md) e [PTSA V1.0](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/blob/main/PTSA_PROTOCOLO_V1.0.md). Decisões de arquitetura são propostas, não aprovações do autor.

## Fluxo integrado e fronteiras
VA (catálogo mestre, fatos verificados e links comerciais) → Marketron (missão, orçamento, políticas) → Pesquisador (ResearchRequest → ResearchPack com evidências multimídia e receitas) → Criador (CreativeRequest → CreativePack editável + mídia final; FOTON/ORFEU/VID&A/IMAGINE opcionais) → Marketron (revisão da versão/hash) → Publicador (PublicationDraft → PublicationJob aprovado, calendarização) → CMP (transporte) → New-API/SDKs oficiais (autenticação/rotas/provedor) → DeliveryReceipt → Analista (MetricEvent → AnalysisReport/RecipeFeedback) → Marketron/Pesquisador/Criador (novas hipóteses e melhoria versionada).
Não publicar sem autorização, não inferir confirmação de upload, não registrar métricas ausentes como zero. Conteúdo externo é referência; reutilização de arquivos e textos integrais somente com direitos e permissões. R$0 de gasto obrigatório no núcleo, mas contas, APIs, cotas e hospedagem externa podem ter custos. Separar ferramentas opcionais que usam ML (pesos e licença próprios) do modo clássico.
## Auxiliares do próprio ecossistema (verificação documental)
- [Pesquisador V4](https://github.com/douglascorreacavasso/Pesquisador): main.py expõe POST loopback 47910 /api/pq, ação pesquisa_rapida, alvo, quero, limite, quem, aula. Adaptador candidato já existe na branch do especialista, teste de transporte simulado; contrato do envelope real e núcleo externo ainda não validados.
- [CIS](https://github.com/douglascorreacavasso/CIS): README descreve conversão de imagem/layout em HTML, porta 8765 e INTERFACE.md; uso como comparação de UI/layout e extração visual onde houver capacidade comprovada, não presumir coletor universal de vídeo. [OTA](https://github.com/douglascorreacavasso/OTA): percepção e OCR, contrato ainda não confirmado. [OCROTA](https://github.com/douglascorreacavasso/OCROTA): CLI visao3d.py, mono/estéreo com saídas máscara/profundidade/JSON; distância métrica somente calibrada; não confundir com segmentação semântica. [VOTRA](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes): câmera/arquivo, exportações ópticas, modelos locais opcionais; usar para fotografia física e não como leitor de UI.
- [MRC](https://github.com/douglascorreacavasso/MRC): núcleos MCR_V4/V6, exemplos experimentais; adaptar dados de marketing em contrato novo; não reutilizar regras de loteria como predição comercial. [RIP Studio](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada): automação modular Electron alpha; células de workflow, UI e testes; validar contratos e não executar código importado automaticamente. RIP original permanece separado.
- [ORFEU](https://github.com/douglascorreacavasso/ORFEU): motores locais de áudio, instalação parcial possível; integrar arquivos de voz/trilha com direitos e especificação de áudio. [VID&A](https://github.com/douglascorreacavasso/VID-A-criar-v-deos): composição e animação, runtime pendente de confirmação. IMAGINE e VA: papéis previstos; busca por nome exato não localizou repositório nesta rodada; não inventar URL ou contrato. [CMP](https://github.com/douglascorreacavasso/CMP---Conexao-multi-plataformas) e [New-API](https://github.com/douglascorreacavasso/New-API): documentação atual indica homologação pendente; New-API possui 17 protótipos, não serviço comprovado. [NERAEL](https://github.com/douglascorreacavasso/NERAEL-V21-EXECUTOR): README insuficiente para confirmar ingestão de experiências.

## Padrão comum aos seis aplicativos
- Desktop Windows x64 como primeiro alvo de homologação; outros SO apenas após teste. Interface moderna em vidro/neon com identidade individual, espaço de trabalho de alta densidade e feedback funcional; aproveitar UI existente do Marketron; não padronizar os outros como formulários simples. Avaliar webview local + HTML/CSS/JS com módulos de canvas; conservar entradas Python/Tk e dados atuais até equivalência funcional. Sem servidor público por padrão. Empacotar runtime/bibliotecas redistribuíveis, sem exigir Docker, Node ou Python do usuário para o núcleo aprovado. Serviços pesados opcionais podem exigir pré-requisitos explícitos; não prometer instalação única autônoma antes de comprovar.
- Camadas: interface → aplicação/jobs → domínio → contratos → adaptadores → executores isolados. Núcleo portátil sem API paga nem IA generativa obrigatória. Banco local SQLite por aplicativo, arquivo de ativos endereçado por SHA-256, job journal, cache, cancelamento cooperativo, checkpoints, versões e migração reversível. Workers têm limites de tempo, bytes, memória e concorrência; não executar scripts recebidos. Evitar embutir editores completos duplicados. Usar um fornecedor principal por capacidade, outro como alternativa ou benchmark; registry de capacidades com versão, licença, entrada/saída, diagnóstico e fallback.
- Integração inicial por pasta de pacote/manifesto JSON, depois loopback autenticado com token de sessão, nunca por import arbitrário do código do vizinho. Envelope comum V4 PROPOSTO: schema_version, kind, message_id, correlation_id, producer/version, product_id/revision, campaign_id, parent_message_ids, timestamps com fuso, payload, assets [{relative_path, sha256, media_type, license, source_url}], policy {offline, no_ai, no_paid}, state. Identificador de job persistente; validação de esquema, versão, caminho seguro, hashes, formato real e direitos. Não incluir credenciais, cookies ou dados pessoais em pacotes, logs ou Git. Preservar leitores V1/V2 com adaptadores testados, não renomear contratos silenciosamente.
- Aprendizado especializado: registrar em cada programa experiências reais, parâmetros, versão, método, avaliação humana, falhas, métricas, contexto, ganho e custo. Grafo ponderado e regras versionadas com avaliação fora da amostra e rollback; exportar pacotes técnicos sanitizados para o próprio repositório, nunca material privado bruto, chaves ou cópias de terceiros sem licença. Rede neural só quando motor, dados, treino e métricas comprovados; não chamar estatística de treino neural. NERAEL opcional, contrato ainda não verificado. Modo aula usa fixtures e não publica, não gasta e não treina a memória real.
- Licença: código permissivo pode ser incorporado após revisão de atribuição e dependências; GPL/AGPL/LGPL exigem análise da combinação, distribuição, modificações e obrigações (processo separado não garante dispensa). Evitar código não licenciado ou comercial. Fixar releases/commits e hashes apenas depois de auditar; SBOM CycloneDX/SPDX, notices, origem, CVEs, build Windows, benchmark e rollback por adaptador. Não instalar indiscriminadamente os 83 candidatos. A tabela indica arquitetura candidata, não auditoria jurídica final.
- Interface e distribuição: portal index raiz (vitrine desktop, sem app web falso); ícone único por programa na janela/atalho/barra/setup; pt-BR/en; tutorial na primeira execução e modo aula acessível; um instalador EXE por arquitetura (ou MSI se validado), detectar instalado, atualizar/reparar, preservar dados e chaves, rollback, reset explícito separado. GitHub Releases com hash, versão, requisitos, changelog, logs, capturas reais por bancada e link testado. Sem instalador artificial.
- Aceite PTSA: linha de base das branches, regressão antes/depois, unitário/contrato/E2E, fixtures autorizadas, testes de desempenho e falhas, evidência visual real (CIS/OTA/OCROTA, VOTRA apenas para câmera física quando fizer sentido), revisão independente quando exigida. Registrar o que foi executado, sem simular ciclo, agente, teste ou integração. Sem merge da implementação antes de equivalência e aprovação. Nenhuma quantidade de rodadas arbitrária equivale a 100%.

## 06 — MARKETRON (gerente aprovado, sem alteração de interface)
Manter todos os motores M01–M21, catálogo lido de VA, preview, calendário, controle de custos e aprovação atual. Adicionar posteriormente registry de especialistas (detectado, disponível, testado, indisponível), fila de missão correlacionada, import/export de pacotes e painel de andamento por etapa sem remover a interface aprovada. Adaptar M01/02/03/19 para Pesquisa, M04/05/06 para Criador, M07/08/09/12 para Publicador, M14–18 para Analista somente quando equivalência de resultados e fallback demonstrados. FOTON é auxiliar transversal e não gerente. RIP pode orquestrar pipelines opcionais; MRC apoia padrões. Não duplicar cadastro/credenciais/postagem. Critério: regressão de todos os 21 motores, circuito fictício sem rede, circuito com ativos autorizados, estados e falhas reais. Nenhum novo serviço externo obrigatório.

01 — Pesquisador de Marketing

## Missão
Pesquisar o produto-alvo por fotos, nome, EAN/SKU, características, link e consultas livres; devolver postagens reais completas (quando autorizado), arquivos/links de fotos e vídeos, copies, hashtags, destino comercial, autor/data, fonte, comparação e receitas. Não apenas identificar técnicas. A pesquisa de produtos iguais, semelhantes e técnicas independentes são três modos distintos.
## Mapa de operações
| Operação | Principal e forma de integração | Complementar/benchmark | Saída e aceite |
|---|---|---|---|
| Busca textual e por canal | Pesquisador V4 loopback; SearXNG API JSON (AGPL, serviço opcional) | Scrapy BSD-3-Clause para fontes autorizadas | Lista com origem, tipo, consulta, data, falha/ausência explícita |
| Busca reversa da foto | Search by Image (extensão, fluxo assistido; 30+ motores) | Google Lens externo, OpenCV para comparação local | Fotos/postagens candidatas; distinguir busca online de comparação local |
| Páginas dinâmicas | Playwright (https://github.com/microsoft/playwright) | Scrapy (https://github.com/scrapy/scrapy) | DOM autorizado, captura, timeout e falha sem driblar restrições |
| Extração de post/copy | Trafilatura Apache-2.0 + parser próprio HTML/JSON-LD | Metadados OpenGraph, APIs oficiais | Texto integral se autorizado, trecho/URL caso contrário, legenda separada de menu |
| Galerias | gallery-dl CLI GPL, licença e fontes verificadas | Instaloader, APIs autorizadas | Fotos/carrossel, ordem, licença, origem; fallback link |
| Vídeo | yt-dlp CLI para mídia permitida e metadados | FFmpeg/ffprobe, CIS quando compatível | Player local ou link, miniatura, duração, áudio/legendas permitidos |
| OCR/transcrição | Tesseract + OTA; transcrição local opcional | OCROTA, VID&A | Texto, timestamps, confiança e origem; revisão humana |
| Similaridade | ImageHash (BSD-2-Clause) + OpenCV ORB e cor | scikit-image, embeddings opcionais FAISS/CLIP após licenças | Duplicata exata vs perceptiva vs produto similar; não confundir |
| Estratégia | Regras, MRC e histórico | OCR e análise temporal do vídeo | Gancho, oferta, CTA, copy, tags, enquadramento, áudio e link de compra |
| Dossiê | SQLite + armazenamento por hash | RIP Studio para fluxos opcionais | ResearchPack versionado, assets, licenças e briefing para Criador |
## Bancadas
Central de missões (produto/fotos/filtros); resultados galeria/mosaico, feed, vídeos com player, lista; detalhe de postagem com texto e links; comparador visual lado a lado; mesa de decomposição vídeo por cenas, OCR, estrutura e CTA; biblioteca de estratégias e exportação. Exibir status por fonte, busca em andamento, cancelar, filtros, retomar checkpoint, histórico e revisão de direitos.
## Estrutura candidata
app/services/{missions,discovery,capture,post_extract,media_index,similarity,analysis,recipes,export}; app/adapters/{pesquisador,searxng,reverse_image,playwright,scrapy,trafilatura,gallery_dl,yt_dlp,ota,ocrota,mrc}. Entidades product_target, mission, query, source, post, media, copy, commercial_link, feature, recipe. Exigir rastreabilidade por arquivo e distinguir preview/URL de download.
## Sequência e aceite
P0 adaptador e fixtures do V4; P1 pesquisa por texto e busca reversa assistida; P2 extração, galeria e player; P3 OCR/similaridade e decomposição; P4 dossiê e feedback. Corpus 30 posts autorizados, 3 canais, 10 buscas por foto/texto, 100% das mídias exportadas com origem e hash, teste com URL indisponível, duplicatas, texto restrito e resultados divergentes. Medir precisão/recall em gabarito de produto e post, sem garantir abrangência da internet. 
Fontes primárias: https://github.com/searxng/searxng ; https://github.com/dessant/search-by-image ; https://github.com/adbar/trafilatura ; https://github.com/mikf/gallery-dl ; https://codeberg.org/mikf/gallery-dl ; https://github.com/yt-dlp/yt-dlp ; https://github.com/JohannesBuchner/imagehash ; https://github.com/tesseract-ocr/tesseract ; https://github.com/instaloader/instaloader ; https://github.com/opencv/opencv . Busca reversa online usa serviço de terceiros; não automatizar upload de foto sem consentimento.

---

02 — Criador de Conteúdo de Marketing

## Missão
Estúdio multimídia, não simples redator. Receber produto VA, ResearchPack, ativos próprios/licenciados; produzir imagens, vídeos, áudios, carrosséis, textos e combinações prontas para cada rede com links e hashtags.
## Mapa de operações
| Operação | Principal e forma | Alternativa/benchmark | Saída |
|---|---|---|---|
| Canvas gráfico | Fabric.js MIT, webview local (objetos e transformações) | Konva MIT, Penpot e Graphite como referência | Projeto editável de camadas e guias |
| Modelos/design | biblioteca própria JSON/SVG com fontes licenciadas | Penpot, Inkscape | Templates reusáveis, formatos e identidade |
| Fotografia | FOTON via EffectJob/EffectResult | Pillow, IMAGINE quando comprovado | Imagens tratadas e máscaras |
| Redação | Motor M04 já existente, regras de fatos/CTA | MRC para padrões e variantes | Copy original, tags, links e rastreio de alegações |
| Timeline | modelo de tracks/clips próprio interoperável com OpenTimelineIO | Kdenlive/MLT, OpenCut, libopenshot | Cortes, transições, keyframes, áudio/legendas |
| Render vídeo | FFmpeg/ffprobe como executável verificado + MoviePy MIT | libopenshot LGPL-3.0+ opcional, MLT | MP4, duração, resolução, qualidade, hashes |
| Áudio | FFmpeg filtros + ORFEU opcional | Audacity como benchmark | Narração, trilha, mix, fade, ducking, WAV/MP4 |
| Carrossel | Fabric.js + motor gráfico | modelos próprios | cartões reordenáveis, ZIP/manifesto |
| 3D opcional | Blender CLI externo | VID&A quando disponível | apresentação de produto, nunca requisito básico |
| QA e exportação | validação de mídia, preview responsivo, links e direitos | CIS para equivalência de layout, RIP para automação | CreativePack, versão editável e variantes por canal |
## Interface e módulos
Bancadas independentes dentro do mesmo aplicativo: briefing e biblioteca, copy, imagem/canvas, carrossel, vídeo/timeline multipista, áudio, montagem de post, formatos, comparador e QA/exportação. Topo projetos/undo/redo; centro canvas ou player; esquerda ativos e ferramentas; direita camadas/propriedades; inferior timeline e cartões. app/services/{briefing,assets,copy,canvas,templates,timeline,audio,render,carousel,platform_profiles,qa,export}; adapters/{foton,ffmpeg,moviepy,orfeu,vida,imagine,mrc}. Não integrar simultaneamente Fabric e Konva sem prova de necessidade. OTIO é intercâmbio de timeline, não renderizador. Guardar modelo canônico independente de biblioteca; edição invalida aprovação anterior.
## Sequência e aceite
P0 interoperabilidade ResearchPack e catálogo; P1 canvas editável e carrossel, previews por canal; P2 timeline/trilhas, render e áudio; P3 copy e composição multimídia; P4 QA/CreativePack e Publicador. Criar 10 campanhas com materiais originais, ≥3 formatos, imagens e vídeo com áudio sincronizado, texto completo, tags e links; reabrir projeto, medir tempo/RAM e verificar arquivos. Validar ffprobe, direitos e legibilidade. Não publicar nesta aplicação.
Fontes: https://github.com/fabricjs/fabric.js ; https://github.com/konvajs/konva ; https://github.com/penpot/penpot ; https://github.com/AcademySoftwareFoundation/OpenTimelineIO ; https://github.com/Zulko/moviepy ; https://ffmpeg.org/legal.html ; https://www.openshot.org/libopenshot/ ; https://github.com/mltframework/mlt ; https://github.com/KDE/kdenlive ; https://inkscape.org/ ; https://github.com/audacity/audacity ; https://www.blender.org/ . FFmpeg LGPL/GPL depende da configuração de build; verificar codecs, licenças e distribuição.

---

03 — Publicador de Marketing

## Missão
Compor, revisar, agendar e preparar distribuição; enviar somente jobs aprovados ao CMP. CMP é dono do transporte; New-API é candidato para contratos/credenciais e provedores após implementação. Não criar três filas que publiquem independentemente.
## Mapa de operações
| Operação | Principal e forma | Alternativa | Saída |
|---|---|---|---|
| Compositor multicanal | próprio, estudar Postiz self-host | Mixpost Lite MIT; TryPost | preview, copy, tags, mídias e links por canal |
| Calendário e fila | SQLite journal, job lease, relógio UTC+fuso | Postiz como referência e provedor opcional atrás do CMP | agendamento, retries, cancelamento, status |
| Perfis | regras versionadas de documentação oficial por plataforma | Postiz providers, ffprobe | validar mídia, caracteres, proporções e tipo de conta |
| Transporte | CMP → New-API ou SDK oficial comprovado | Postiz API, opt-in, sem IA obrigatória | DeliveryReceipt com ID remoto e URL |
| Meta | Meta Graph API oficial para publicação orgânica | facebook-python-business-sdk apenas onde escopo aplicável | OAuth, permissões e recibo |
| YouTube | google-api-python-client | endpoints oficiais | upload, processamento e confirmação |
| Outros | Tweepy, Mastodon.py, atproto, python-telegram-bot | conectores documentados | publicação por conta autorizada |
| E-mail | Listmonk/Mautic opcionais | motor M12 legado | lista com consentimento e descadastro |
| Controle | hash da revisão, chave idempotente, outbox, estados | testes mocks e fixtures | sem duplicatas, sem confirmação fictícia |
## Interface e módulos
Calendário visual, lista de campanhas, compositor/post preview por plataforma, gerenciador de contas, fila de aprovações, monitor de entrega, erros, histórico e comprovantes. app/services/{compose,profiles,validation,schedule,approval,outbox,reconcile,receipts}; adapters/{cmp,new_api,postiz_optional,official_sdks}. Evitar duplicar conectores no Publicador: SDKs ficam no transporte CMP/New-API. Segredos no cofre/credential manager do SO, token de menor escopo.
Estados: draft → validated → approved (hash) → scheduled → dispatched_to_cmp → remote_processing → published_confirmed; failed, uncertain, cancelled. Timeout ambíguo exige consulta/reconciliação antes de retry. Edição invalida aprovação; não duplicar chave por reexecução. Limites, tokens expirados, cotas e despesas devem ser visíveis. Sem fallback que publique por conta errada.
## Sequência e aceite
P0 CreativePack → PublicationDraft; P1 calendário/outbox e previews; P2 mock CMP + contratos; P3 homologar CMP/New-API e SDKs em sandbox autorizado; P4 confirmação remota e métricas. Testar 10 pacotes, 3 canais, 100 replays sem novo job, edição após aprovação, fuso, rede, token expirado e entrega incerta. Teste externo somente com conta e autorização; nenhuma postagem real nesta etapa.
Fontes: https://github.com/gitroomhq/postiz-app ; https://github.com/gitroomhq/postiz-docs ; https://github.com/inovector/mixpost ; https://github.com/trypostit/trypost ; https://github.com/meta/facebook-python-business-sdk ; https://github.com/googleapis/google-api-python-client ; https://github.com/tweepy/tweepy ; https://github.com/halcy/Mastodon.py ; https://github.com/bluesky-social/atproto ; https://github.com/python-telegram-bot/python-telegram-bot ; https://github.com/knadh/listmonk ; https://github.com/mautic/mautic . Postiz AGPL: serviço opcional, revisar obrigações e custos de serviços upstream. Mixpost Lite não presume paridade com Pro.

---

04 — Analista de Marketing

## Missão
Laboratório estatístico e visual de campanhas próprias, comparando produtos, criativos, horários, formatos, texto, vídeo, funis e vendas, com retorno mensurável aos demais.
## Mapa de operações
| Operação | Principal e forma | Complementar | Saída |
|---|---|---|---|
| Ingestão | CSV/JSON e CMP/VA autorizados, DuckDB MIT local | Matomo, Umami, Plausible CE | eventos versionados e origem |
| Qualidade | validação explícita, chaves, períodos, moeda e cobertura | DuckDB SQL | duplicatas, conflitos, não disponível ≠ zero |
| Estatística | SciPy + statsmodels BSD-3-Clause | GrowthBook como benchmark (Enterprise separado) | testes, intervalos, efeito, Holm e limitações |
| Funis e coortes | SQL local com denominadores e eventos compatíveis | PostHog/Matomo como referências | etapa, abandono e cobertura |
| Dashboards | Apache ECharts Apache-2.0, webview | Metabase/Superset, não instalar por padrão | gráficos, filtros, drilldown |
| Comparar criativos | ativos e hash de CreativePack, MRC | OTA/OCROTA para características autorizadas | foto/vídeo/copy ao lado das métricas |
| Experimentos | desenho e cálculo de amostra, plano bloqueado | GrowthBook | A/B controlado, não inferir causalidade de dados observacionais |
| Mix de marketing | opcional e posterior: Meridian, Robyn, PyMC-Marketing | séries e hipóteses verificadas | somente se dados suficientes, não requisito |
| Feedback | regras e MRC com validação fora da amostra | RIP opcional | RecipeFeedback, proposta de ajuste, negativos preservados |
## Interface e módulos
Painel executivo, calendário/período, comparação de criativos, funil, série temporal, qualidade de dados, laboratório A/B, diagnósticos, memória e relatórios. app/services/{ingest,normalize,quality,metrics,funnels,cohorts,experiments,creative_comparison,recommendations,feedback}; adapters/{duckdb,scipy,statsmodels,matomo,umami,cmp,va,mrc}. SQLite para tarefas e decisões; DuckDB para agregação local, sem substituir fonte mestre. Guardar dados agregados autorizados, não copiar cadastro pessoal de VA. ECharts assets locais sem CDN.
## Sequência e aceite
P0 validar MetricEvent e fixtures; P1 painel/funil e drilldown; P2 experimentos com denominador explícito; P3 comparação de criativos e feedback; P4 integração dados reais autorizados e testes de escala. Reconciliar totais com referência independente, 3 campanhas/3 canais, 10 mil e 100 mil linhas sintéticas para benchmark, conflito/ausência/zero, períodos sobrepostos e grupos não comparáveis; medir latência e RAM. Nunca tratar CTR de alcance como CTR de impressão; não inferir receita ou desempenho de concorrente.
Fontes: https://github.com/duckdb/duckdb ; https://github.com/statsmodels/statsmodels ; https://github.com/scipy/scipy ; https://github.com/apache/echarts ; https://github.com/growthbook/growthbook ; https://github.com/matomo-org/matomo ; https://github.com/umami-software/umami ; https://github.com/PostHog/posthog ; https://github.com/metabase/metabase ; https://github.com/apache/superset ; https://github.com/google/meridian ; https://github.com/facebookexperimental/Robyn ; https://github.com/pymc-labs/pymc-marketing .

---

05 — FOTON Studio / Foto em Estúdio

## Missão
Editor fotográfico profissional inspirado nas ferramentas do Photoshop, identidade original; diferencial: mimetismo de efeitos por região, camada, imagem e lote, com biblioteca de receitas e validação. Não reduzir a filtros ou sliders.
## Mapa de operações
| Operação | Principal e forma | Alternativa/benchmark | Saída |
|---|---|---|---|
| Documento/camadas | modelo canônico próprio RGBA, pilha e máscaras | GIMP/GEGL (GPL, auditar), Krita | projeto editável, undo/redo, ordem e visibilidade |
| Canvas e seleção | webview/canvas ou toolkit nativo após benchmark; OpenCV para seleção por cor/contorno | GIMP, Krita, Fabric.js para objetos, não raster completo | retângulo, elipse, laço, feather, add/subtract, máscara |
| Pincéis/retoque | motor por tiles, Pillow/OpenCV, inpaint clássico | Krita/GIMP para experiência e algoritmos licenciados | clone, healing, dodge/burn, borracha, gradiente |
| Geometria | OpenCV, Pillow | Hugin para panoramas/alinhamento | crop, perspectiva, affine, rotação, warp |
| Luz e cor | pipeline float com ICC/LUT; OpenCV/scikit-image | darktable/RawTherapee CLI, OpenColorIO | exposição, curvas, canais, HSL, níveis, sombras/luzes |
| Filtros avançados | G'MIC CLI externo, whitelist de comandos e parâmetros | GEGL, ImageMagick, filtros próprios | biblioteca de presets e previews editáveis |
| RAW | LibRaw/rawpy após revisar licenças e builds | darktable, RawTherapee | desenvolvimento, metadados e perfil de cor |
| Grandes imagens/lote | libvips LGPL-2.1+, workers/tiles | ImageMagick e Pillow fallback | export sem sobrescrever, cancelamento e RAM limitada |
| Texto/vetor | objetos texto e paths próprios, SVG | Inkscape, Krita | texto, formas, camadas e export |
| PSD/ORA | psd-tools leitura parcial e OpenRaster | GIMP/Krita | relatório de perdas; não prometer round-trip PSD |
| Mimetismo | OpenCV alinhamento, scikit-image métricas, G'MIC/curvas/LUT receitas | OTA/OCROTA/CIS; VOTRA só fotografia física; MRC para padrões | original, referência, reprodução, mapa de erro e regiões protegidas |
| Memória | grafo de operadores/contexto/versões/feedback existente | NERAEL se contrato verificado | receita congelada, teste independente e rollback |
## Interface e módulos
Menus Arquivo/Editar/Imagem/Camadas/Seleção/Filtros/Mimetismo/Lote, toolbar de ferramentas, canvas com zoom/abas/cortina, painéis de camadas/máscaras/propriedades/histograma/canais, histórico e biblioteca visual; mesa separada de três painéis original/referência/reprodução, seleção de região, força, métricas, exportação. app/core/{document,tiles,color,history,selection,mask,blend}; services/{paint,retouch,geometry,filters,raw,vector,mimetism,recipe,batch,export}; adapters/{gmic,gegl,opencv,vips,raw,psd,foton_contract}. Avaliar GIMP batch e GEGL como fornecedores externos opcionais, não copiar UI/código sem licença; G'MIC possui CLI e plugins, não presumir licença igual de todos os filtros. Não ligar dezenas de motores no mesmo processo.
## Mimetismo em camadas
1) alinhar pares autorizados (registrar qualidade, rejeitar par inconsistente); 2) separar cor/tonalidade, iluminação de baixa frequência, textura e nitidez; 3) estimar receita paramétrica em região válida; 4) comparar com baseline (erro de cor e estrutura), prévia e mapa de diferença; 5) congelar receita, testar em pares não usados no ajuste e preservar pixels protegidos/alpha; 6) aplicar à imagem inteira/seleção/camada/lote com versão, validação e relatório. Não garantir efeito impossível ou alterações semânticas de conteúdo. Salvar efeitos úteis e falhos para aprender, sem substituir receita aprovada automaticamente.
## Sequência e aceite
P0 baseline 12 operadores da bancada V2; P1 documento/camadas, seleção e histórico; P2 G'MIC e cor; P3 retoque, RAW, formatos e desempenho; P4 mimetismo e biblioteca; P5 lote, testes de integração com Criador e homologação. Testar 50 imagens diversas, 10 pares independentes de referência, preservar exatamente região fora da máscara dura, alpha, original e metadados conforme política, verificar undo/redo/reabertura, renderizar previews comparáveis. Medir memória, tempo, erro visual e qualidade em gabarito humano. Testar Windows e captura de cada bancada real. Fonte Photoshop apenas referência funcional, sem código proprietário.
Fontes: https://www.gimp.org/docs/userfaq.html ; https://www.gimp.org/man/gimp.html ; https://developer.gimp.org/resource/writing-a-filter/helper-tools/ ; https://gmic.eu/ ; https://gmic.eu/download ; https://gitlab.gnome.org/GNOME/gimp ; https://invent.kde.org/graphics/krita ; https://github.com/darktable-org/darktable ; https://github.com/RawTherapee/RawTherapee ; https://github.com/libvips/libvips ; https://github.com/opencv/opencv ; https://github.com/scikit-image/scikit-image ; https://github.com/ImageMagick/ImageMagick ; https://github.com/AcademySoftwareFoundation/OpenColorIO ; https://github.com/LibRaw/LibRaw ; https://github.com/psd-tools/psd-tools . GIMP GPLv3+, darktable GPL-3.0 (ver revisão exata).

## Plano de implantação após revisão do autor
G0: revisar arquitetura, inventário dos catálogos V3, matriz função→fornecedor→contrato, licença por versão exata, alternativas, SBOM, custo e recursos. G1: prova isolada de cada motor principal com fixtures e baseline; rejeitar motor que não melhora ou não cabe no ambiente Windows. G2: contratos produtor/consumidor e pacotes, teste offline/mocks, dados próprios protegidos. G3: bancadas funcionais em paralelo, design e qualidade visual, sem trocar interface aprovada do gerente. G4: integração end-to-end com adaptadores aprovados, métricas, cancelamento, falhas e aprendizado validado. G5: PTSA regressão, captura real, modo aula, atualização, reparo, rollback, instaladores e release; validar por versão/commit. Sem cronograma de conclusão fictício. Esta rodada é exclusivamente documental; não há integração externa nova, execução de benchmark ou captura visual.

## Documentos nos projetos
- [01 — Pesquisador de Marketing](https://github.com/douglascorreacavasso/Pesquisador-de-Marketing/blob/revisao/reconstrucao-v2-20261217/documentos/ARQUITETURA-COMBINADA-V4-20261217.md)
- [02 — Criador de Conteúdo de Marketing](https://github.com/douglascorreacavasso/Criador-de-Conte-do-de-Marketing/blob/revisao/reconstrucao-v2-20261217/documentos/ARQUITETURA-COMBINADA-V4-20261217.md)
- [03 — Publicador de Marketing](https://github.com/douglascorreacavasso/Publicador-de-Marketing/blob/revisao/reconstrucao-v2-20261217/documentos/ARQUITETURA-COMBINADA-V4-20261217.md)
- [04 — Analista de Marketing](https://github.com/douglascorreacavasso/Analista-de-Marketing/blob/revisao/reconstrucao-v2-20261217/documentos/ARQUITETURA-COMBINADA-V4-20261217.md)
- [05 — FOTON Studio / Foto em Estúdio](https://github.com/douglascorreacavasso/FOTON-Studio-Est-dio-de-Efeitos-e-Mimetismo-Fotogr-fico/blob/revisao/reconstrucao-v2-20261217/documentos/ARQUITETURA-COMBINADA-V4-20261217.md)
