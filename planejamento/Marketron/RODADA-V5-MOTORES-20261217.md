# Rodada V5 — provas de integração e triagem de licenças
17/12/2026. Autor: Douglas Corrêa Cavasso. Escopo: avançar arquitetura V4 sem alterar o Marketron aprovado. Branch de trabalho dos cinco especialistas: revisao/reconstrucao-v2-20261217. Não é homologação.
## Provas de código publicadas
| Especialista | Código | Teste/commit | Limite |
|---|---|---|---|
| Pesquisador | app/descoberta_v3.py | dbf64ed916506763aae4113abd6c6f22be2d479c | Trafilatura, ImageHash e cliente SearXNG loopback (servidor simulado); sem busca reversa externa/coleção real de redes |
| Criador | app/video_v3.py | 192012a2a498049ed1a3cdd1c5fb45958d1e5b86 | MoviePy/FFmpeg, render de cenas, trilha opcional; teste de duas fotos, não timeline interativa |
| Publicador | app/fila_v3.py | eeb671e61faf3240297d6334f2eef7e698568c89 | outbox SQLite com 100 replays e reserva concorrente previstos no teste; sem CMP/New-API ou publicação |
| Analista | app/laboratorio_v3.py | 8a8153da5b454c4302c6bdd6a2e625e8d8816bf7 | SciPy Fisher, Wilson/Newcombe, Holm; sem dashboard ou dados reais |
| FOTON | app/mimetismo_v3.py | 969e5a47c71eecfbd1c8456766c774291c631114 | OpenCV LAB, transferência de cor, máscara e Delta E76; par sintético separado, sem mimetismo espacial completo |
README de cada branch contém comandos, limites e link à arquitetura. CI Linux/Windows acionada, resultados ainda não confirmados neste registro. Dependências de prova declaradas; não são SBOM final nem lockfile completo. Nenhuma troca de entrada legada, merge em main, instalador, captura ou envio externo.
## Triagem documental de fontes primárias
| Componente | Licença/condição verificada na fonte | Decisão |
|---|---|---|
| Trafilatura | Apache-2.0 https://github.com/adbar/trafilatura/blob/master/LICENSE | prova de biblioteca |
| ImageHash | BSD-2-Clause https://github.com/JohannesBuchner/imagehash/blob/master/setup.py | prova de biblioteca |
| SearXNG | AGPL-3.0 https://github.com/searxng/searxng ; API https://docs.searxng.org/dev/search_api | serviço opcional local, JSON deve estar habilitado |
| Fabric.js | MIT https://github.com/fabricjs/fabric.js/blob/master/LICENSE | candidato para canvas |
| MoviePy | MIT https://github.com/Zulko/moviepy/blob/master/LICENCE.txt | prova de biblioteca |
| FFmpeg | LGPL/GPL depende do build https://github.com/FFmpeg/FFmpeg/blob/master/LICENSE.md | prova local; distribuição exige inventário do binário/codecs |
| Mixpost Lite | MIT; edição Pro comercial https://github.com/inovector/mixpost | benchmark ou adaptador após aprovação |
| Postiz | AGPL, serviço self-host https://github.com/gitroomhq/postiz-app | não incorporar sem auditoria de licença e infraestrutura |
| DuckDB | MIT https://duckdb.org/faq | próximo candidato de ingestão |
| SciPy | BSD e componentes com outras licenças https://github.com/scipy/scipy/blob/main/LICENSES_bundled.txt | prova estatística; revisar distribuição |
| statsmodels | BSD-3-Clause https://github.com/statsmodels/statsmodels | candidato estatístico complementar |
| ECharts | Apache-2.0 e avisos de subcomponentes https://github.com/apache/echarts/blob/master/LICENSE | candidato visual |
| OpenCV | Apache-2.0 nas versões modernas https://opencv.org/license/ | prova de cor LAB |
| scikit-image | BSD, conferir textos de subcomponentes https://github.com/scikit-image/scikit-image/blob/main/LICENSE.txt | candidato de métricas |
| libvips | LGPL-2.1-or-later https://github.com/libvips/libvips | candidato de lote |
| G'MIC | CeCILL em variantes distintas https://github.com/GreycLab/gmic/blob/master/README.md | avaliar CLI e filtros individualmente |
A triagem consulta fontes dos projetos, não audita todas as 83 referências, versões exatas e transitivas. Não representa autorização jurídica de redistribuição.
## Próxima decisão técnica
Após CI, revisar falhas e resultados; comparar provas com baseline, medir desempenho e validar materiais representativos. Integrar à interface apenas após testes de contrato e QA. Prioridades: descoberta de post real autorizada, canvas e timeline editáveis, contrato CMP e transporte oficial, dashboard/ingestão e camada raster profissional com G'MIC/GEGL. Modo aula isolado; não publicar/gastar sem autorização. Protocolo Universal e PTSA permanecem normativos.
## Verificação posterior da CI
Foram consultadas as execuções dos commits de teste e observadas cinco conclusões success:
- [Pesquisador](https://github.com/douglascorreacavasso/Pesquisador-de-Marketing/actions/runs/50076782154)
- [Criador](https://github.com/douglascorreacavasso/Criador-de-Conte-do-de-Marketing/actions/runs/50076789883)
- [Publicador](https://github.com/douglascorreacavasso/Publicador-de-Marketing/actions/runs/50076573182)
- [Analista](https://github.com/douglascorreacavasso/Analista-de-Marketing/actions/runs/50076797988)
- [FOTON](https://github.com/douglascorreacavasso/FOTON-Studio-Est-dio-de-Efeitos-e-Mimetismo-Fotogr-fico/actions/runs/50076807242)
Estas conclusões confirmam a CI das provas individuais, não a interface, a instalação ou serviços externos.
## Prova cruzada V5
Marketron em [branch separada de ensaio](https://github.com/douglascorreacavasso/Marketron/tree/revisao/prova-integrada-v5-20261217), commit 86c815ba41254bd4f018390d45b190d5cc52bcd5: ferramentas/prova_integrada_v5.py e workflow prova-integrada-v5.yml. As cinco revisões são fixadas por SHA. Fluxo sintético offline: HTML autorizado → referência de postagem → briefing construído pelo ensaio → FOTON cor → arte + vídeo → manifesto de mídias → rascunho e replay da fila → análise de métricas sintéticas independentes. Artefatos esperados: PNGs, MP4 e relatório JSON. Não testa integração pela interface do gerente nem publicação. [Execução CI](https://github.com/douglascorreacavasso/Marketron/actions/runs/50077378849) ainda em andamento na consulta. Nenhuma alteração no Marketron main nesta rodada.
