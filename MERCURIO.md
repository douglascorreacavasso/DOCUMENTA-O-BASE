# MERCÚRIO — Motor de Inteligência Comercial

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV79%20-%20MERC%C3%9ARIO/INV79-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20MERC%C3%9ARIO.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV79 - MERCÚRIO](imagens-dos-programas/INV79%20-%20MERC%C3%9ARIO/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (esfera mercurial orbital prateada e M dourado) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.


**Autor e idealizador:** Douglas Corrêa Cavasso  
**Revisão:** 17/12/2026 | **Versão local:** 0.4.0 (candidata de desenvolvimento, não homologada)  
**Prioridade:** altíssima | **Perfil:** aplicativo de computador, operação local; conectores externos opcionais e autorizados.  
**Repositório previsto:** `MERCURIO-Inteligencia-Comercial`. A pesquisa na instalação GitHub não retornou o projeto e a consulta direta retornou HTTP 404. O conector disponível permite escrever em repositórios existentes, mas não oferece operação de criação de repositório. A presente ficha não significa que o código do MERCÚRIO tenha sido publicado. Não há release ou instalador homologado.

## 1. Propósito e escopo

Motor independente e reutilizável de investigação comercial: identificar produtos, variantes, equivalências funcionais, ofertas, concorrentes, fornecedores e possíveis fabricantes; normalizar atributos, registrar evidências e comparar preços historicamente. Consumidores prioritários: MARKETRON, Vendedor Assistente, PESQUISADOR e CMP. O MERCÚRIO investiga o mercado; não substitui marketing, vendas ou gestão de integrações. Pode alimentar PREGÃO, CIS, OTA, OCROTA, MRC, MNEMOS, RIP Studio e Arquiteto Infinity mediante contratos futuros. Não realiza compras automaticamente.

O programa distingue identidade candidata, mesmo GTIN a revisar, modelo candidato, modelo a revisar, variante, conflito, semelhante e ausência de evidência. Equivalência funcional exige critérios técnicos por categoria e revisão. Similaridade não significa identidade, marca comum não comprova fabricante, GTIN com dígito válido não prova titularidade. Preço total somente quando frete conhecido; comparar moeda, condição, unidade, região, especificação e disponibilidade compatíveis. Preço histórico abaixo do mínimo observado não comprova propaganda enganosa. Não inferir estoque indisponível apenas por oferta ausente.

## 2. Identidade e experiência

Ícone próprio preservado: esfera mercurial orbital prateada e M dourado, em SVG, PNG e ICO multirresolução. Paleta: fundo #101C29, painéis #192E3E, bordas #2B4352, ciano #68DFDF, dourado #EAC580, prata #EDF5F7, verde #79D6AA, coral #F3A5A0. Vidro azulado, menu lateral, cartões e gráficos com distinção explícita entre dados reais e fictícios. Referências funcionais: PriceBuddy (preço/histórico), UnoPim (catálogo), Changedetection.io (monitoramento). Mimetismo de organização funcional, sem alegar incorporação do código nem copiar marcas. A interface atual é HTML/CSS/JS servida em loopback pelo Python; Tkinter legado preservado. Janela desktop nativa e único instalador de produção ainda pendentes.

## 3. Bancadas e 28 módulos

| Bancada | Módulos e estado atual |
|---|---|
| 01 Visão geral | 01 Central de Inteligência: indicadores e amostra local, parcial |
| 02 Pesquisa e catálogo | 02 Pesquisa Universal: pesquisa local paginada; 03 Identificação: GTIN/modelo declarados; 16 Variantes: atributos e conflitos; 17 Classificação: categoria informada. Todos parciais |
| 03 Equivalência comercial | 04 Equivalência: regras, RapidFuzz, investigação de candidatos em todo o catálogo e parecer humano; calibração probabilística pendente |
| 04 Mimetismo visual | 05 Mimetismo: duas fotos, dHash, histograma RGB, SHA-256; OpenCLIP, OCR, FAISS e geometria pendentes |
| 05 Preços e histórico | 06 Comparador: custo total se frete conhecido; 07 Histórico: observações locais; 13 Detector de falsas promoções: apenas comparação histórica, parcial |
| 06 Radar | 08 Radar: preço-alvo e mudanças em HTML salvo; 19 Disponibilidade: estado declarado; automação remota pendente |
| 07 Rede comercial | 09 Concorrentes, 10 Fornecedores, 11 Fabricantes, 20 Reputação: resumos de fontes/atributos quando disponíveis; investigação avançada planejada |
| 08 Mercado e tendências | 14 Tendências, 15 Análise de mercado, 18 Geografia: amostras locais; modelos, cobertura externa e análise geográfica pendentes |
| 09 Rentabilidade | 12 Calculadora: receita, custo, frete, tributos e taxas informados; núcleo local funcional |
| 10 Laboratório | 21 Memória: observações e revisões; 22 Experimentos: comparação inicial, sem aprendizagem automática; 25 Modo Aula: planejado |
| 11 Integrações | 23 Automação: planejada; 24 Integrações: exportação JSON local e contratos futuros; 26 Relatórios: JSON local |
| 12 Fontes e sistema | 27 Administração de Fontes: importação CSV/JSON/HTML e capacidades; 28 Autodiagnóstico: verificação inicial de dependências e testes |

## 4. Arquitetura e fluxo

Pesquisa ou arquivo autorizado → aquisição (CSV/JSON/HTML atual; APIs e crawlers futuros) → extração estruturada → normalização de identidade, unidades, preços e datas → SQLite com observações e hashes → geração de candidatos → evidências textuais/visuais/técnicas → conflitos e classificação → revisão humana → histórico, radar e relatórios → exportação versionada e integrações autorizadas. Aprendizado futuro recebe feedback revisado, não altera regras em produção sem validação.

Dados locais SQLite WAL, esquema versão 2, segregação entre demonstração e real, observações por fonte/ID/data, preços em centavos, histórico e pareceres. API loopback, validação de Host e token para POST, limites de upload; sem abertura automática à internet. O painel inicial limita a amostra a 100 ofertas por ambiente; v0.4 adiciona pesquisa normalizada paginada do catálogo inteiro (25 por página na UI, API até 100) e investigação individual com candidatos de todo o catálogo. A pesquisa atual percorre o catálogo, não é indexação FAISS nem busca remota. Exportação contempla todo o ambiente. Comparação usa índice heurístico, não probabilidade calibrada.

## 5. Matriz de reaproveitamento

| Referência | Papel | Estado |
|---|---|---|
| https://github.com/jez500/pricebuddy | Preços, cartões, histórico e alertas | Referência; licença/compatibilidade a revisar |
| https://github.com/unopim/unopim | PIM, famílias, atributos e variantes | Referência; integração futura |
| https://github.com/dgtlmoon/changedetection.io | Monitorar mudanças e disponibilidade | Candidato; monitor local próprio ativo |
| https://github.com/moj-analytical-services/splink | Resolução probabilística de entidades | Pendente |
| https://github.com/facebookresearch/faiss | Busca vetorial | Pendente |
| https://github.com/scrapy/scrapy | Coleta autorizada, robots e limites | Pendente |
| https://github.com/microsoft/playwright | Páginas dinâmicas autorizadas | Pendente |
| https://github.com/rapidfuzz/RapidFuzz | Evidência textual | Integrado e testado, fallback stdlib |
| https://pillow.readthedocs.io/ | Evidência de imagem | Integrado e testado |
| https://github.com/scrapinghub/extruct ; https://github.com/scrapinghub/price-parser | Metadados e valores | Candidatos |
| https://github.com/huggingface/sentence-transformers ; https://github.com/megagonlabs/ditto | Similaridade semântica | Candidatos |
| https://github.com/mlfoundations/open_clip ; https://github.com/zxing-cpp/zxing-cpp | Visão e códigos | Candidatos |
| https://github.com/dedupeio/dedupe ; https://openrefine.org/ | Reconciliação, limpeza | Candidatos |
| https://github.com/duckdb/duckdb ; Polars, PyArrow | Analítica e intercâmbio | Candidatos |
| https://echarts.apache.org/ ; Apprise | Gráficos e notificações | Candidatos |
| AtroPIM, Pimcore, Akeneo CE | Referências adicionais PIM | Candidatos |
| PaddleOCR, OpenCV, ImageHash, Pint, Pandera | OCR, imagem, unidades, qualidade | Candidatos |
| River, Statsmodels, APScheduler, FastAPI, Keyring, PyWebView/PySide6 | Aprendizagem, estatística, agendamento, contratos, segredos, desktop | Candidatos |

Recursos independentes: [KNIME](https://www.knime.com/), [Apache Hop](https://hop.apache.org/), [Orange](https://orangedatamining.com/) para fluxos e análise; [WDC Products](https://webdatacommons.org/largescaleproductcorpus/wdc-products/) e [WDC LSPC](https://webdatacommons.org/largescaleproductcorpus/v2/) para avaliação; [GS1](https://www.gs1.org/) para códigos e classificação; [Schema.org](https://schema.org/Offer) para ofertas; [Mercado Livre Developers](https://developers.mercadolivre.com.br/), [eBay Browse API](https://developer.ebay.com/api-docs/buy/browse/overview.html), [Open Food Facts](https://world.openfoodfacts.org/), [PNCP](https://www.gov.br/pncp/pt-br) e [Compras.gov.br](https://www.gov.br/compras/pt-br) para fontes autorizadas. Google Merchant API somente para catálogos autorizados. Compras públicas separadas de varejo. Nenhum conector comercial remoto foi homologado; fontes, quotas, licenças, disponibilidade e termos devem ser reavaliados antes de uso. A mesclagem deve ser feita por interfaces/adaptadores, sem presumir compatibilidade de licenças ou redistribuição.

## 6. Continuidade, testes e operação

- 0.1.0: núcleo local SQLite/Tkinter, catálogo, histórico, rentabilidade, ícone e testes.
- 0.2.0: 12 bancadas HTML/JS, API local, mimetismo funcional e fluxograma.
- 0.3.0: RapidFuzz, Pillow, monitor de capturas HTML sucessivas, segregação de pareceres, esquema v2.
- 0.4.0: pesquisa paginada no catálogo completo, busca por termos normalizados e investigação individual além do recorte inicial; teste HTTP com 125 ofertas sintéticas, incluindo candidato fora do recorte de 100. Regressão executada nesta rodada: 44 testes unitários, 9 verificações HTTP da v2, 8 verificações da v3 e 8 grupos de verificações da v4 aprovados (69 grupos/casos contabilizados; não são 69 ciclos PTSA). Teste de sintaxe JavaScript aprovado. Validação interativa de navegador e Windows ainda não homologadas. Capturas das versões 0.2/0.3 são prévias estáticas dos templates com dados do motor, não prints de interação.

Execução de desenvolvimento: Python 3.10+; instalar dependências de `requirements-engines.txt` e iniciar `python webapp.py` na raiz do pacote; navegador local 127.0.0.1. Backup antes de atualizar banco; v0.4 mantém esquema v2. Preservar ZIP 0.3 e backup para rollback. Não distribuir instalador legado como se empacotasse a UI atual. Não publicar bases privadas, credenciais ou dados reais. A coleta futura deve respeitar autorização, termos, robots.txt, limites de frequência e minimização de dados. Não afirmar que similaridade visual prova identidade.

## 7. Roadmap e critérios de homologação

1. Criar repositório independente quando houver capacidade e autorização; preservar versões e publicar documentação, código, evidências, ícone e página de apresentação.
2. Coleta autorizada: Scrapy/Playwright, conectores oficiais, agendamento, rastreabilidade de URL e data, deduplicação e limites; sem contornar autenticação.
3. Splink e FAISS: avaliação de candidatos, corpus rotulado WDC e amostras próprias, precisão/recall/F1, revisão de falsos positivos; não fundir automaticamente variantes incompatíveis.
4. Visão: OpenCLIP/OCR/GS1, evidências separadas, testes com produtos parecidos, embalagens, fotografias e condições distintas.
5. Monitoramento, catálogo PIM, fontes autorizadas, alertas, rede comercial, tendências e reputação; separar observação, inferência e hipótese.
6. Contratos versionados com MARKETRON, Vendedor Assistente, PESQUISADOR, CMP e demais beneficiários. Testes de compatibilidade, consentimento e isolamento.
7. Desktop profissional, ícone em janela e barra, tutorial inicial, instalador Windows x64 único com atualização, reparo, backup, rollback e distribuição em Releases. INDEX na raiz é vitrine, não aplicativo remoto. Download só quando artefato existir. Testar instalação limpa, atualização e desinstalação; acessibilidade e interface interativa.
8. Aplicar [Protocolo Universal](PROTOCOLO.md) e [PTSA](PTSA_PROTOCOLO_V1.0.md) com evidências, logs, regressões, licenças/SBOM, testes de escala e revisão. Não declarar homologação sem comprovação.

**Registro:** documento técnico inicial em Markdown, sem alterar fichas anteriores nem atribuir número de catálogo concorrente. A versão Word cumulativa e a atualização do índice geral poderão ser avaliadas quando o repositório independente existir. A publicação desta ficha não equivale à publicação do software.


## Rodada 05 — 0.5.0 (17/12/2026)
Base 0.4 preservada; pacote local 0.5 com 115 arquivos e SHA-256 `e7a12b3ce448cfdfd296fe6ba666bdc9c4b7a724f485bcb4fa36bdf6ad013f78`. Adicionado coletor HTTPS manual experimental pela CLI (autorização expressa, robots.txt, intervalo entre requisições, TLS, IP público fixado, bloqueio de redirects e limites de resposta), conectado ao monitor de capturas e histórico. Transporte avaliado com mocks; não houve coleta comercial real, automação ou integração Scrapy. O parser robots padrão não cobre integralmente RFC 9309; sem limite global entre processos. Adicionada avaliação de pares rotulados na bancada Laboratório e endpoint local /api/benchmark, com matriz de confusão, precisão, recall, F1 e acurácia; rótulos e resultados por par, isolamento real/demo, sem calibração probabilística ou validação WDC. Receitas Windows atualizadas para empacotar webapp.py, templates, ícone e dependências, com Inno Setup para instalador único; ainda não compiladas nem homologadas. Esquema SQLite 2 preservado.

Regressão: 56 testes unitários aprovados (44 anteriores e 12 novos), 29 grupos HTTP aprovados (9+8+8+4), sintaxe JS aprovada. Chromium novamente bloqueado por ERR_BLOCKED_BY_ADMINISTRATOR, sem prints interativos novos. Tentativa de instalar faiss-cpu não encontrou distribuição no ambiente; FAISS, Splink, Scrapy, OpenCLIP, Changedetection.io, OCR/GS1, WDC e integrações próprias permanecem pendentes. Repositório independente pesquisado novamente e consulta direta retornou 404; conector sem operação de criação. Não houve publicação do código, release ou homologação de instalador. Registro documental não substitui execução real nem representa conclusão do produto. Próxima prioridade: validar coleta autorizada real, integrar motores especializados com dependências disponíveis, corpus independente e build Windows; observar Protocolo Universal/PTSA sem contabilizar testes como ciclos.


## Rodada 1/5 — revisão 0.5.0-r1 (17/12/2026)
Base local 0.5.0 preservada. Código do núcleo SQLite, motores locais, coletor HTTPS, CLI e novos adaptadores publicado em [planejamento/MERCURIO/0.5.0-r1](planejamento/MERCURIO/0.5.0-r1/README.md), commits 50009b7e4ee41e4d16ea5a268e06fdc4146ab395 e c2e9ef41d4bf81a503ba079095eafd34e936281e. A interface web/Tkinter, assets binários e conjunto completo de testes permanecem no pacote local; publicação parcial, não repositório independente. A estrutura integral foi preparada para futura criação. Pacote local 139 arquivos, SHA-256 773df9a755bd63b814637f9ffa5910c9353bb0434ab214f30cf8fd453a5fbd5b.

Implementados adaptadores opcionais: spider Scrapy para URLs explícitas autorizadas, JSON-LD, robots, UA e atraso, sem redirects; linkagem Splink 4 com priors manuais não calibrados, pares entre fontes, limite 500, sem fusão automática; FAISS IndexFlatIP, OpenCLIP com checkpoint local e fallback lexical/RGB/cosseno. Novos recursos por CLI, não UI. As quatro instalações nativas falharam por ausência de distribuição acessível. Sem coleta comercial real, sem resultados nativos, sem modelo carregado. Caminho Scrapy precisa validação TLS/robots e proteção DNS em ambiente autorizado.

Benchmark público histórico Abt-Buy, 128 registros com preços declarados (64+64), 4.096 pares, 26 positivos de referência. Preços não atuais; timestamp é marcador de importação. Limiar 0,80, fallback RapidFuzz: TP 6, FP 2, FN 20, TN 4068; precisão 75%, recall 23,08%, F1 35,29%. Busca lexical cosseno: Top-1 18/26 (69,23%), Top-5 23/26 (88,46%), MRR 0,7866. Imagem fallback: Top-1 5/5 em fotos scikit-image recomprimidas/redimensionadas, não equivalência de produtos diferentes. Não generalizar amostra enviesada. 63 testes unitários aprovados e 2 pulados por dependências, 29 grupos de API anteriores aprovados, 4 grupos de API pública aprovados; testes_api_v4 preservados. Métricas não são ciclos PTSA.

Próxima prioridade: validar nativamente Scrapy/Splink/FAISS/OpenCLIP, calibrar e avaliar com conjuntos independentes, atacar falsos positivos de variante e baixo recall; depois 09 Changedetection.io, 10 OCR/GS1, 11 WDC. Integrações 12–14 e instalador 15 pendentes. Não declarar produto finalizado.
