# MERCÚRIO 0.5.0-r1 — fonte incremental
Autor e idealizador: Douglas Corrêa Cavasso. Registro 17/12/2026.
Esta pasta contém código-fonte dos novos adaptadores, não a distribuição integral. Aplicar na raiz do pacote local 0.5.0-r1, que preserva a base 0.5.0, incluindo mercurio/core.py, mercurio/engines.py, mercurio/collection.py, UI e testes. Não é um aplicativo autônomo. Destino futuro: MERCURIO-Inteligencia-Comercial.

Scrapy (config JSON: authorized, urls, contact, delay): python -m mercurio.spider CONFIG.json --db DB.sqlite --backend scrapy. Somente páginas públicas expressamente autorizadas, JSON-LD explícito; pré-verificação robots e intervalo, sem redirects. Fallback HTTPS: --backend fallback. Não executar com URLs não confiáveis; o caminho Scrapy ainda não fixa IP na conexão. Verificar TLS, regras robots e limites reais em ambiente autorizado antes de produção.

Linkagem: python -m mercurio.advanced --backend fallback link --db DB.sqlite. Splink opcional, prior não calibrado, máximo 500 registros, só pares entre fontes, sem fusão destrutiva.
Busca textual: python -m mercurio.advanced text --db DB.sqlite "consulta".
Busca visual: python -m mercurio.advanced image consulta.jpg foto1.jpg foto2.jpg.
OpenCLIP exige checkpoint local confiável e compatível; --checkpoint CAMINHO. Texto para imagem exige --text-query e checkpoint; fallback não é semântico multimodal. FAISS opcional, fallback cosseno exato.
Não há homologação de Scrapy, Splink, FAISS e OpenCLIP: as quatro instalações falharam no ambiente (sem distribuições acessíveis). As métricas são dos fallbacks. Sem coleta comercial real, sem instalador final. Os 125 registros sintéticos continuam nos testes de regressão; teste público independente usa 128 ofertas históricas Abt-Buy, 64+64, 26 correspondências conhecidas, 4096 pares. Preços históricos, data de importação não é data de observação. Não redistribuir dataset original sem verificar termos.
Dedup: limiar 0,8, TP=6, FP=2, FN=20, TN=4068, precisão 75%, recall 23,08%, F1 35,29%. Busca lexical: 18/26 top1, 23/26 top5, MRR 0,7866. Imagem: 5/5 top1 em fotos públicas scikit-image redimensionadas/recomprimidas (não catálogo de produtos). 65 testes unitários contabilizados, 63 aprovados, 2 pulados por dependências; 29 grupos API de regressão + 4 grupos API público aprovados. Não são ciclos PTSA.
Próximo: validar bibliotecas nativas com ambiente de instalação e pesos autorizados, calibrar com divisão independente e testar coleta autorizada. Não publicar credenciais, bancos privados, modelos sem licença ou dados pessoais.

Complemento: núcleo SQLite, motores locais, coleta HTTPS, benchmark e entrada CLI preservados também nesta pasta. Com os módulos publicados, a execução CLI com subcomando explícito não depende da interface. A interface web/Tkinter, os recursos gráficos e os testes completos permanecem no pacote local.

Correção de revisão: cinco níveis não nulos no comparador Jaro-Winkler (exato, três limiares e else); contexto TLS BrowserLike no caminho Scrapy. Ambos os caminhos nativos continuam sem homologação. A pasta não contém a interface completa nem os recursos binários. Pacote local completo 139 arquivos, SHA-256 773df9a755bd63b814637f9ffa5910c9353bb0434ab214f30cf8fd453a5fbd5b.
