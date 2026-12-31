# PLAYER — Rodada 08: UV, atlas, materiais, pintura e exportação 2D/3D

Complementa as referências da rodada 01 (glTF, shaders, importação de imagens) com operadores UV, atlas, baking, pintura e exportação de sprites; foco no comportamento da ferramenta, não no desenho dos aplicativos de referência. Separar original editável, intermediários, metadados e formato runtime.

Critérios planejados, não resultados de testes. A URL comum a mais de um projeto conta uma vez.

## 08-SEAMS — [Seams, Blender 5.0](https://docs.blender.org/manual/en/5.0/modeling/meshes/uv/unwrapping/seams.html)
- **Origem:** Blender Foundation; manual versionado. **Acesso:** trecho indexado primário; leitura integral não confirmada. **Direitos:** licença da página não revista; consulta indexada; sem copiar imagens e tutoriais.
- **Observação documentada:** Marcação de cortes relaciona topologia e deformação da parametrização; costuras ajudam na abertura de superfícies e podem ser tratadas de formas diferentes conforme pintura.
- **Aplicação proposta:** Editor UV do PLAYER: definir costuras explícitas com vínculo face/aresta, analisar alongamento; preservar malha original e permitir desfazer alteração UV.
- **Critério independente a executar:** Malhas civis sintéticas cubo, cilindro, toróide: áreas e parceiros de aresta conservados; UV finitos; cortes marcados persistem ao salvar/reabrir.
- **ID:** `source:1df8cf3e0653b92578e21dfe` · conceito `concept:r08:seams`.

## 08-UVOPS — [UV Operators, Blender 4.5 LTS](https://docs.blender.org/manual/en/4.5/modeling/meshes/editing/uv.html)
- **Origem:** Blender Foundation; manual versionado. **Acesso:** trecho indexado primário; leitura integral não confirmada. **Direitos:** licença da página não revista; consulta indexada; sem reproduzir conteúdo visual.
- **Observação documentada:** Métodos de projeção e empacotamento têm objetivos diferentes; ilhas menores podem reduzir distorção em troca de espaço ocupado e costuras. Margens têm relação com resolução.
- **Aplicação proposta:** Oficina UV: alternativas de unwrap, modo pintura versus lightmap, padding em pixels convertido para UV por resolução; reportar ocupação e distorção separadamente.
- **Critério independente a executar:** Quad de 1024 px e margens de 1,4,8 px em atlas sintético; verificar distância mínima de segmentos e nenhuma sobreposição não autorizada. Testar textura não quadrada.
- **ID:** `source:4a09fb926cac30648986941a` · conceito `concept:r08:uvops`.

## 08-BAKE — [Render Baking, Blender 5.0](https://docs.blender.org/manual/pt/5.0/render/cycles/baking.html)
- **Origem:** Blender Foundation; manual oficial PT. **Acesso:** trecho indexado primário; leitura integral não confirmada. **Direitos:** licença página não revista; consulta indexada, sem copiar material.
- **Observação documentada:** Baking converte materiais e iluminação em mapas; requer destino apropriado e UV para textura; mapas normais precisam do espaço correto; bordas exigem margem.
- **Aplicação proposta:** Não misturar mapa de cor, normal e dados. Criar receita versionada de bake para ativos próprios; preview e commit explícitos, canais declarados.
- **Critério independente a executar:** Cubo/plano sintéticos: fundo, margem e mapa constante conhecidos; comparar diferença no nível de texel interior, reconstrução de normal angular, nenhum efeito em áreas fora da ilha.
- **ID:** `source:5a2e6235be2266928122eb8e` · conceito `concept:r08:bake`.

## 08-BBMODES — [Blockbench Overview & Tips](https://blockbench.net/wiki/guides/blockbench-overview-tips/)
- **Origem:** Blockbench; wiki oficial. **Acesso:** página oficial consultada. **Direitos:** licença documental não revista; não copiar telas, assets, plugin ou marca.
- **Observação documentada:** Ferramentas distinguem modo estrutural, pintura e animação; pivot, UV, texturas e canais temporais têm controles próprios, inclusive proteção de alpha.
- **Aplicação proposta:** Reforçar mesas existentes do PLAYER sem outro editor: sincronizar seleção por ID entre visão 3D e UV, travar alpha opcionalmente, fornecer timeline e backups.
- **Critério independente a executar:** Pintar uma face original e conferir somente texels mapeados; alteração de pivot preserva malha local; Undo retorna hash; mudar modo não muda projeto; teste de seleção 2D/3D.
- **ID:** `source:c7967c23b96ad19572e1bfdb` · conceito `concept:r08:bbmodes`.

## 08-BBBEDROCK — [Bedrock Modeling and Animation](https://blockbench.net/wiki/guides/bedrock-modeling/)
- **Origem:** Blockbench Wiki / Microsoft Creator Portal; guia oficial específico do formato. **Acesso:** página oficial consultada. **Direitos:** direitos do titular, guia relativo a Minecraft; não copiar modelos, texturas, animações ou pacotes.
- **Observação documentada:** Hierarquia de ossos e pivôs, templates de UV e animações por keyframes são conceitos independentes; detalhes seguem o formato Bedrock, não um padrão universal.
- **Aplicação proposta:** Criar rig genérico de personagem fictício, pivô e pai explícitos; manter importador separado do formato. Não replicar criatura do guia nem importar animações de jogos alheios.
- **Critério independente a executar:** Rig inventado de três juntas: poses locais→globais coerentes; mudança de pai não cria ciclo; posição do pivot conferida com coordenadas de referência; mesmo clip serializa sem alteração de duração.
- **ID:** `source:1073dcf6f42b796674340c0b` · conceito `concept:r08:bbbedrock`.

## 08-XATLAS — [xatlas: mesh parameterization / UV unwrapping](https://github.com/jpcy/xatlas)
- **Origem:** Jonathan Young / jpcy; README repositório original. **Acesso:** página oficial consultada. **Direitos:** MIT conforme https://github.com/jpcy/xatlas/blob/master/LICENSE ; dependências e exemplos exigem conferência própria; nenhum código copiado.
- **Observação documentada:** Segmentação de charts e empacotamento são fases separáveis; cortes podem duplicar vértices UV sem alterar quantidade de índices; callbacks suportam cancelamento.
- **Aplicação proposta:** Especificar contrato de motor atlas independente do renderer: mapear vértice de saída ao original e retornar áreas, número de charts, resolução, uso e cancelamento.
- **Critério independente a executar:** Malha triangulada com 2 materiais: índice/triângulos conservados; duplicação só na costura; reempacotar 3 resoluções sem alterar geometria; cancelamento preserva último resultado válido.
- **ID:** `source:c37c1965a06f6ed70fb4654b` · conceito `concept:r08:xatlas`.

## 08-KTX — [KTX File Format Specification 2.0](https://registry.khronos.org/KTX/specs/2.0/ktxspec.v2.html)
- **Origem:** Khronos Group; especificação técnica. **Acesso:** página oficial consultada. **Direitos:** especificação e direitos Khronos; não copiar tabelas/diagramas nem assumir licença de código.
- **Observação documentada:** KTX2 registra offsets e tamanhos para níveis de mip e suporta esquemas de supercompressão; transmissão por níveis pode oferecer representação inicial menor.
- **Aplicação proposta:** Pipeline de runtime com manifest de dimensões, semântica de canal, níveis, compressão e fallback; manter PNG/original editável; validar suporte da GPU em vez de inferir.
- **Critério independente a executar:** Fixtures geradas: offset fora do arquivo rejeitado; níveis coerentes e upload correto; comparar memória e tempo observados, não presumir ganho; imagem de fallback preservada.
- **ID:** `source:4d5263dd1fcfc6abc6f8ead2` · conceito `concept:r08:ktx`.

## 08-SPRITE — [Sprite-sheet](https://aseprite.org/docs/sprite-sheet/)
- **Origem:** Aseprite; documentação oficial. **Acesso:** página oficial consultada. **Direitos:** direitos de documentação/software; consulta; não copiar programa/assets.
- **Observação documentada:** Importação de folhas usa offset, tamanho e folga; exportação seleciona camadas e quadros conforme tags. Atlas agrupa ativos para runtime.
- **Aplicação proposta:** Oficina 2D: preservar arquivo de autoria com layers e frames, gerar atlas + metadados de retângulo, pivot, duração, rotação/trim declarados.
- **Critério independente a executar:** Quatro quadros sintéticos em atlas irregular: importação reconstrói pixels e duração exatamente, tags selecionam só frames planejados; trim não altera pivot do sprite animado.
- **ID:** `source:5b53e79d8162aaa677b9908a` · conceito `concept:r08:sprite`.

## 08-ATLASCLI — [CLI — Aseprite](https://aseprite.org/docs/cli)
- **Origem:** Aseprite; referência oficial de opções. **Acesso:** página oficial consultada. **Direitos:** direitos do titular; documentação; não reproduzir comandos completos nem copiar código.
- **Observação documentada:** Pode exportar imagem empacotada e metadados; duplicação de pixels de borda por extrusão é opção distinta de margem; seleção de camadas altera saída.
- **Aplicação proposta:** Distinguir padding (espaço livre), extrusion (bordas replicadas), trim e packing determinístico; exportar um contrato de metadados próprio para PLAYER/FOTON.
- **Critério independente a executar:** Atlas sintético 4 cores sólidas: amostrar bilinear no limite e mips definidos, sem vazamento fora do limiar de cor pré-declarado; repetição do mesmo seed e inputs produz bytes iguais.
- **ID:** `source:17bc1fa15bf862ced6a4fc2e` · conceito `concept:r08:atlascli`.
