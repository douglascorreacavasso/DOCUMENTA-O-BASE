# 39 — OCROTA — Visão óptica, geometria 3D e OCR espacial
**Idealização e desenvolvimento:** Douglas Corrêa Cavasso · **Revisão técnica:** 15/12/2026 · **Estado:** evoluções 1–32; instalador Windows 0.1.1 candidato anterior; desenvolvimento PTSA de contornos e integração opcional.
[Repositório oficial](https://github.com/douglascorreacavasso/OCROTA) · [Word histórico](39%20-%20OCROTA.docx) · [Revisão anterior](atualizacoes/2026-12-14/39%20-%20OCROTA.md).
Documento técnico individual corrente em Markdown. O Word anterior continua intacto; seus bytes e layout não foram atualizados.

## 1. Identidade, objetivo e usuários
Transformar fotografias e pares estéreo em evidência de profundidade, figura/fundo/desconhecido, contornos, regiões, nuvens, superfícies e texto espacial. Uso em geometria assistida, revisão de reconstruções, mimetismo e inspeção. A reconstrução limita-se a superfícies observáveis; uma vista não demonstra o lado oculto. Não é observador de tela nem motor de câmera contínua. OTA interpreta o ambiente digital e VOTRA captura o ambiente físico.

## 2. Arquitetura e componentes
| Camada | Módulos / responsabilidade |
|---|---|
| Entrada | visao3d.py: imagem, EXIF, estéreo ou modelo monocular, máscaras 0/127/255. |
| Qualidade | stereo_quality.py, diagnostico_estereo.py, alinhamento_estereo.py: consistência esquerda/direita e diagnóstico, correção vertical conservadora. |
| Fotometria | fotometria3d.py, auto_fotometria.py, fusao_fotometrica.py, nitidez3d.py: exposição, perfis e diferenças de nitidez. |
| Consenso e recuperação | consenso3d.py, multiescala3d.py, recuperacao3d.py, regularizacao3d.py: revisão e rejeição conservadora; lacunas não equivalem a observação. |
| Geometria | regioes3d.py, medidas3d.py, nuvem3d.py, malha3d.py: regiões de continuidade, centro e extensão visível, PLY e triangulação. |
| Contornos | contornos_visiveis.py (candidato): caminhos de componentes da máscara, buracos, caixa, área em pixels, contato com desconhecido e borda de imagem. |
| OCR | ocr_camadas.py e ocr_espacial.py: Tesseract e associação a camada/posição métrica quando disponível. |
| Pipeline | pipeline3d.py: cópias verificadas, manifesto, etapas, opção --contours no candidato. |
| Desktop | ocrota_app.py, visualizador_local.py, superficies_local.py, explorar_regioes.py, relatorio_medicoes.py: exploração, rotação e medidas A–B com histórico JSON/CSV. |
| Distribuição | instaladores/ocrota.iss e workflows: candidato Windows x64 0.1.1 testado em CI, anterior aos novos contornos. |

## 3. Fluxograma
```mermaid
flowchart TD
 A[Imagem ou par autorizado] --> B{Tipo de entrada}
 B -->|Monocular| C[Profundidade relativa]
 B -->|Estéreo| D[Calibração, diagnóstico e retificação]
 D --> E[Disparidade e confiança]
 E --> F[Z métrico calibrado]
 C --> G[Máscara figura/fundo/desconhecido]
 F --> G
 G --> H[Regiões, contornos e OCR]
 H --> I[Nuvem / superfície quando suportada]
 I --> J[Visualização, medições, exportação e manifesto]
```
A profundidade métrica usa Z = f*B/(d+offset), com parâmetros do par calibrado. Coordenadas e extensão descrevem superfície visível; não dimensões totais. Contornos novos pertencem à máscara de figura, não a classes semânticas de objetos. Buracos internos são contornos topológicos; áreas desconhecidas continuam desconhecidas.

## 4. Instalação, operação e interface
Python 3.10–3.12. Instalar requirements.txt e, se for utilizar modelo monocular, requirements-mono.txt; Tesseract é externo para OCR. Windows: instalador candidato 0.1.1 disponível no repositório, sem assinatura e com homologação física/rollback integral pendentes. Não contém as novas alterações de branch. Para código candidato:
```bash
python -m pip install -r requirements.txt
python programa/motores/ocrota_app.py
python programa/motores/contornos_visiveis.py resultado3d/mascara.png --out contornos.json
python programa/motores/pipeline3d.py esquerda.png direita.png --out resultado --fx 700 --fy 700 --cx 320 --cy 240 --baseline-m 0.12 --contours
```
Os números são exclusivamente exemplos; substitua pelos parâmetros reais e use imagens estéreo retificadas. O modo --contours é opcional, registra visible_contours no manifesto e falha explicitamente se a máscara não estiver disponível. Não sobrescreve o resultado standalone. Visualizadores locais permitem girar pontos/superfícies, isolar regiões e medir vértices. O desktop antigo não tem novo controle de contornos; CLI é a entrada implementada nesta rodada.

## 5. Resultados históricos e novos testes
Benchmark histórico Middlebury Motorcycle: cobertura 82,86%, MAE de disparidade 1,118 px, IoU camada até 3 m 88,04%, Spearman 0,959. Não representa generalização nem comparação de versões antigas. Consenso da evolução 12: cobertura cai de 82,86% para 63,23%; erro axial médio dos pixels aceitos cai de 5,46 cm para 3,48 cm; conjuntos aceitos diferem. Erros regionais graves podem permanecer.
- Base: 147f0455818f408c9a04f807b474d2963211ed9e.
- [PR 1](https://github.com/douglascorreacavasso/OCROTA/pull/1): [contornos](https://github.com/douglascorreacavasso/OCROTA/commit/335e712d2f924ec40ec431a793db352f4a344ab4), [integração opcional](https://github.com/douglascorreacavasso/OCROTA/commit/4e02f617317d77cf9fc206ab7d09f8f699d13023). Branch ptsa/visao-20261215, sem incorporação à versão oficial.
- 100 máscaras sintéticas parametrizadas: área 540 pixels, caixa 24×24, buraco, contato com desconhecido; entradas inválidas e borda. A primeira execução [49593992533](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49593992533) confirmou etapa de unitários/fotografias e referência/perfis. Segundo candidato acrescenta integração com máscara válida e falta de máscara. [CI final 49594437491](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49594437491): 94 testes unitários aprovados, incluindo as 100 sementes de contornos, mais referência estéreo, perfis, integração completa e integração do alinhamento estéreo aprovadas. Log do job 152720441220 conferido. Verde no contrato de contorno e pipeline testados, não na homologação física/desktop.
- Comando local de regressão: definir PYTHONPATH=programa/motores:programa/testes:programa/ferramentas (separador ; no Windows) e executar python -m unittest discover -s programa/testes -v. Para benchmark de referência: python programa/testes/test_visao3d.py --out evidencias.

## 6. Critérios de promoção e limitações
A aprovação do traçado de máscara não homologa o reconhecimento de contorno físico ou precisão subpixel. Validar curvas naturais com referência vetorial, erro de borda, IoU, continuidade/topologia, sensibilidade a sombra/reflexo/oclusão e comparação antes/depois. Para profundidade: dados com verdade de referência independente e erro por cobertura comum; para medidas: erro axial/radial em alvos físicos. Para monocular: inferência real, ordenação de profundidade e abstenção de metros; para OCR: CER/WER e localização; para malha: reprojeção e erros de superfície. Não preencher parte oculta como fato.
Próximos marcos: multivista, superfícies 360° com evidência, classificação semântica, material/textura, validação em GPU e condições reais, controle na GUI e instalador atualizado com testes em máquina limpa. Manter a matriz verde apenas para contratos aprovados. Capturas novas não coletadas.

## 7. Vizinhos, segurança e manutenção
CIS fornece diagnóstico de artefatos; MRC, padrões; HIP, coerência; OTA e VOTRA podem consumir contornos e geometria com metadados de calibração. Não enviar fotos privadas a serviço remoto. Pesos externos são baixados somente conforme configuração. Preservar resultados originais, manifestos e versões. Dados desconhecidos não são estimativa confirmada. Rollback por não incorporar o PR ou reverter commits após integração; o executável anterior não foi substituído.

## 8. Continuidade PTSA — integração desktop e bancada neural
- [Commit desktop](https://github.com/douglascorreacavasso/OCROTA/commit/fc2ef53307eacee4e7f198ee7f9ad1fb64c5736d): a janela candidata inclui "Exportar contornos", que passa --contours ao pipeline, combina com OCR/alinhamento e usa o painel de progresso/manifesto existente. Incluído contornos_visiveis no build PyInstaller. O instalador 0.1.1 anterior permanece intacto.
- [CI](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49596832513): 95 testes aprovados, incluindo montagem de argumentos da GUI com e sem contornos, referência estéreo, perfis, integração completa e integração do alinhamento. Aprovação do controlador e pipeline, não da aparência real da janela nem do executável recompilado.
- [Commit neural](https://github.com/douglascorreacavasso/OCROTA/commit/a8b63ccb32f864f85576c6a84d7df2371ef53648): bancada programa/ferramentas/neural_smoke.py, PYTHONPATH=programa/motores. Usa Depth Anything V2 com fotografia pública astronaut, verifica inferência finita, máscara, exportação relativa e ausência de distância em metros, preserva imagens e JSON como artefato. [CI neural](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49597195438) concluída com sucesso (job 152730283930, log verificado). Inferência real em fotografia pública, 13,9721% da imagem como figura candidata, máscara e exportação relativa aprovadas; artefato neural-smoke com imagens e JSON publicado. Verde para execução e contrato testados, não para precisão geométrica. Não mede acurácia métrica ou subpixel.
- PR 1 aberto; desktop físico e novo instalador ainda não homologados.

## 9. Continuidade PTSA — fusão multivista e referência neural (15/12/2026)
- [Fusão multivista](https://github.com/douglascorreacavasso/OCROTA/commit/cf1a5251883de28f0fb24ce96bd73b788252145a): programa/motores/multivista.py e fusao_multivista.py reaproveitam SceneFusion do OTA (commit a6b10695f9444786974fb4226a6f607400f9e97f). Recebe 2–100 pastas de resultado estéreo calibrado, manifesto explícito de unidades m, cena estática declarada, IDs e fontes distintos, intrínsecos [fx,fy,cx,cy] e matriz rígida world_from_camera 4x4 por vista. Exclui máscara 127 (desconhecida), profundidade inválida e escala relativa. Exporta observados.ply, multivista.ply (apoio de pelo menos duas vistas) e multivista.json. Não estima poses, não preenche oclusões nem prova registro correto. Uso: `python programa/motores/multivista.py vistas.json --out modelo --voxel-m 0.025 --step 2`.
- [Bancada fotográfica](https://github.com/douglascorreacavasso/OCROTA/commit/c3b7f4c66e2b8f27810714ac4f5874c917839ced): validar_multivista.py usa as duas fotografias reais Middlebury Motorcycle com calibração conhecida e consistência estéreo; registra cobertura, erro axial esquerdo e suporte de duas vistas. Não mede erro da superfície fundida. A bancada neural amplia a validação para duas fotografias (astronauta e Motorcycle, com referência de ordenação na segunda).
- [Regressão](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49599086652) e [bancada neural ampliada](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49599070488): ambas concluídas com sucesso. Regressão de 98 testes, referência estéreo, perfis, integração e alinhamento aprovados; duas vistas reais produziram 3.052 voxels observados, 2.585 com suporte de ambas (84,70%), voxel 5 cm. Profundidade esquerda: cobertura 72,53% e MAE axial 0,04655 m nos pixels aceitos; não é erro da nuvem fundida. Benchmark neural Motorcycle: Spearman 0,977084 da ordenação de profundidade versus disparidade de referência; não equivale a 97,7% de acurácia, nem métrica em metros. Artefatos de CI preservados. Verde para fusão registrada e referência testada, não reconstrução universal. PR 1 aberto. Registro automático, reconstrução 360°, geometria oculta, interface multivista e instalador atualizado continuam pendentes.

## 10. Continuidade PTSA — registro automático de vistas (15/12/2026)
- [Implementação](https://github.com/douglascorreacavasso/OCROTA/commit/e79f982374f6ba283a460a1e878c148b72c7a767): registrar_multivista.py estima poses métricas relativas entre vistas estáticas, ordenadas e sobrepostas, com intrínsecos conhecidos, ORB/PnP, validação em pontos reservados e confronto com profundidade atual. Reutiliza pose_multivista.py e registro_relativo.py adaptados do VOTRA (commit 92fdb351b863de8eb3001cc6f07ce01681712633). Exclui regiões desconhecidas e rejeita cobertura abaixo de 15%, fontes duplicadas, vistas não métricas e cadeia inconsistente.
- Uso: `python programa/motores/registrar_multivista.py vistas.json --out poses.json`, seguido de `python programa/motores/multivista.py poses.json --out modelo`. Manifesto de entrada igual ao anterior sem matrizes; 2–100 vistas. Saída no sistema da primeira câmera somente se todas forem aceitas. [Ajuste de metadados](https://github.com/douglascorreacavasso/OCROTA/commit/8dfd7517d272028a72e6574870a91f826fc8d697) diferencia registro declarado de pose manual/externa na fusão.
- [Regressão inicial](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49605965491): 100 testes aprovados, incluindo registro e fusão de três vistas renderizadas e rejeição sem publicação; referência estéreo, perfis, integração, alinhamento e fusão fotográfica real também aprovados. [Regressão do ajuste de metadados](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49606236407) concluída com sucesso: 100 testes aprovados, inclusive registro e fusão. Teste integrado usa três imagens renderizadas com deslocamento analítico e rejeição de vista sem textura sem publicar manifesto. Não é registro global desordenado, fechamento de ciclo, correção de deriva ou homologação física. PR 1 permanece aberto.

## 11. Continuidade PTSA — isolinhas subpixel (15/12/2026)
- [Commit](https://github.com/douglascorreacavasso/OCROTA/commit/52babc45854fb9084176a50c80f01ace418d359f): contorno_subpixel.py utiliza marching squares com interpolação linear de campo escalar contínuo, rejeita campos binários e constantes, exclui NaN e máscara desconhecida 127, identifica linhas fechadas ou abertas e fornece coordenadas fracionárias e comprimento em pixels. Exemplo: `python programa/motores/contorno_subpixel.py distancia_m.npy --level 3.0 --mask mascara.png --out iso.json`. Isolinha de profundidade é cruzamento de nível Z, não contorno físico garantido. Não interpola geometria oculta.
- [CI](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49610963948): regressão completa concluída com sucesso: 103 testes, referência estéreo, perfis, integração, alinhamento e fusão fotográfica. 100 círculos analíticos com centro e raio fracionários, exigência de erro radial máximo inferior a 0,04 pixel e erro de comprimento inferior a 1%, lacunas desconhecidas e rejeição de campos binários. Todos os limites analíticos estabelecidos foram aprovados. Não representa erro óptico medido em imagens reais. PR 1 aberto.

## 12. Rodada 9 — aprendizagem supervisionada de aparência de materiais (15/12/2026)
[Commit f92d911](https://github.com/douglascorreacavasso/OCROTA/commit/f92d91129f5c6dadc9dd777811bc7e48729938e8): programa/motores/material_learning.py adapta o MLP OTA (3ffa527c770cb52cf4319f588c29c915e0ad9842), com histograma de cores, rede 537→32→4, classes paper, wood, metal, plastic. Manifesto JSON de recortes contém image, material, group, verified=true. Exige rótulos humanos, grupos separados, todas as classes e ausência de duplicatas de bytes/pixels. Treino: python programa/motores/material_learning.py train exemplos.json --validation-group sessao-teste --out materiais.json --consent. Inferência: python programa/motores/material_learning.py predict recorte.png --model materiais.json. Pesos candidatos, hashes, matriz de confusão e abstenção; não verifica composição física nem propriedades mecânicas. [Falha inicial](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49617672834): chave de serialização roles versus materials. [Correção](https://github.com/douglascorreacavasso/OCROTA/commit/95c27b96b2790605839d3c8c97381cf545093fc4) alinha contrato. [Nova CI](https://github.com/douglascorreacavasso/OCROTA/actions/runs/49618032499): concluída com sucesso: 105 testes, incluindo treinamento e inferência de materiais, além das referências e integrações anteriores. Experimento sintético de 60 recortes, 48 treino/12 validação, mínimo 90% e abstenção. Acervo físico rotulado ainda necessário. PR 1 aberto.
