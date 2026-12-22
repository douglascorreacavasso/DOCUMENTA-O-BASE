# 60 — ARGOS — Investigador e Testador de Mundos Virtuais

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/60%20-%20ARGOS/D60-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20ARGOS.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [60 - ARGOS](imagens-dos-programas/60%20-%20ARGOS/LEIA-ME.md) · 0 imagens.


**Idealização e direção:** Douglas Corrêa Cavasso. **Data:** 17/12/2026. **Prioridade:** altíssima. **Modalidade:** desktop local (Windows alvo; Linux utilizado em testes). **Repositório:** [ARGOS](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais).

## Objetivo
Investigar jogos, simulações e ambientes 2D/3D de maneira autônoma. Detectar colisões, atravessamentos, regiões inacessíveis, incoerências de regras e comportamentos, reproduzir falhas, reduzir sequências causais, registrar evidências e testar regressões. Separar falha observada, cobertura insuficiente e aprovação restrita ao escopo.

## Arquitetura
Vinte motores: Core, Explorer, Vision, Navigator, Collision, Physics, Geometry, Behavior, Rules, Stress, Mutation, Swarm, Memory, Learning, Replay, Regression, Evidence, Validator, Bridge e Laboratory. Interface local com 14 bancadas: central, mundos 2D/3D, geometria, física, visão, interfaces, regras e mutações, multiagentes e estresse, reprodução, memória e regressão, evidências, integrações, modo aula e espacial. Referências funcionais: Playwright UI Mode/Trace Viewer, TESTAR, Allure e AltTester. Implementação própria, sem alegar fork desses programas. Identidade: olho investigador com sensores orbitais; fundo #0A1220, painéis #111F30, bancadas #172A3E, âmbar #F5BD64, ciano #69D6E7, verde #66DBAB, coral #FF818E.

## Convergência tecnológica
| Motor | Fontes e combinação | Estado |
|---|---|---|
| Explorer/Navigator | iv4XR, aplib, Recast, Go-Explore | Integração nativa pendente |
| Mutation | Hypothesis e GÊNESIS | Planejado |
| Learning | ML-Agents, Gymnasium, Stable-Baselines3, MNEMOS | Planejado |
| Geometry | NumPy, Trimesh, FCL, OCROTA/VOTRA | NumPy/Trimesh testados localmente; FCL pendente |
| Physics | MuJoCo e CINÉTICA | Trajetória sintética local; dinâmica pendente |
| Vision/Interface | OpenCV, Playwright, TESTAR, Airtest, OTA/ÍRIS/CIS | OpenCV e Playwright testados localmente |
| Memory/Evidence | SQLite, MRC, CIS, Allure, OpenTelemetry | SQLite e hashes locais; demais pendentes |
| Validation | CERBERUS e PTSA | Contrato planejado |

Consultar [matriz de convergência](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/main/docs/MATRIZ_V03.md), [pesquisa tecnológica](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/main/docs/PESQUISA.md) e [roteiro](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/main/docs/ROTEIRO.md). Verificar licenças e versões fixadas antes da redistribuição; disponibilidade gratuita não implica licença aberta.

## Fluxo
Selecionar alvo autorizado → estabelecer baseline/contrato → observar estados → explorar ações → verificar invariantes → detectar falha → reproduzir/reduzir → exportar evidências com SHA-256 → encaminhar correção → repetir cenário → comparar regressões → CERBERUS/PTSA → armazenar experiência. Cobertura insuficiente = inconclusivo. Não acessar sistemas externos ou dados reais sem autorização.

## Beneficiários
PLAYER (jogabilidade e colisão), Studio Games (malhas, texturas e física), XODÓ (corpos, articulações e esteiras), CAIN e CAIN Autotelic (estabilidade e comportamento emergente), MYSITE (desktop e mobile), ORIGAMI (dobras e autointersecção), ROBOFICINA e Mesa3D (espaço e movimento). ARGOS investiga; CERBERUS verifica critérios universais. Integrações reais ainda pendentes.

## Estado verificável
- Pacote local v0.4.0 preservado: 49/49 testes reexecutados em Linux, 14 bancadas e capturas históricas do protótipo.
- A análise contínua calcula a menor distância esfera/caixa estática ao longo de segmentos lineares XYZ. Detecta atravessamento entre amostras; não equivale à física dinâmica.
- Malha indexada: faces duplicadas/degeneradas, arestas abertas/não-manifold e orientação; não comprova ausência de autointersecção.
- Repositório público encontrado vazio e inicializado nesta rodada; publicação documental confirmada no commit [a814365](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/commit/a8143659f3a98d04e1ac3566fe65b5cbb3933fcc). Não confundir a suíte local completa com arquivos efetivamente enviados ou execução CI remota.
- [Arquitetura](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/main/docs/ARQUITETURA_V03.md), [evolução v0.4](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/main/docs/EVOLUCAO_V04.md), [fluxograma](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/main/docs/fluxograma.svg), [ícone vetorial](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/main/assets/argos.svg), [evidência histórica dos testes](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/main/evidence/v04/unit-tests.txt).

## Continuidade e aceitação
1. Transferir integralmente código, UI, ícones e exemplos; comparar hashes e executar CI.
2. Autointersecção e colisão de malhas complexas, navegação 3D, física real e aprendizado.
3. Adaptadores instrumentados e testes antes/depois nos programas beneficiados.
4. Instalador único Windows com atualização, reparo, preservação dos dados e rollback; capturas reais, testes de instalação limpa e release.
5. Gate independente [PTSA](PTSA_PROTOCOLO_V1.0.md) e [Protocolo Universal](PROTOCOLO.md), homologação e atualização documental.
 
**Limites:** sem instalador Windows compilado/homologado, sem integração real com jogos-alvo ou aprovação integral PTSA. Ficha técnica Markdown corrente; documento mestre Word e edição binária individual pendentes. Nenhuma renumeração de registros anteriores.

## Complemento de publicação — 17/12/2026
Núcleo v0.4 publicado no [commit d75976b](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/commit/d75976b7c9854fee0f7f4ec351b60757174ff894): dez arquivos Python, contrato de observação, exemplo executável, testes e portal index. Verificação 11/11 blobs Git idênticos às fontes e ao novo arquivo de testes locais; 7/7 testes novos aprovados em execução local, além dos 49 testes da versão completa preservada. [Evidência](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/main/evidence/publicacao/testes-nucleo.txt). Interface integral e binários permanecem no pacote local, não publicados. Não é CI remota nem release homologada.


## Evolução v0.5 — 17/12/2026
Candidato incremental de colisões estáticas entre triângulos: AABB + SAT, contato coplanar, faces degeneradas, orçamento de pares e laudos com hash. Pacote local: 15 bancadas e 63/63 testes (49 anteriores + 14 novos), incluindo 120 pares aleatórios e verificações de simetria, translação e orientação. As 15 telas foram exercitadas em Chromium com transporte HTTP local de teste; zero erros JS. O motor e 13 testes portáveis foram publicados no [PR #1 em rascunho](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/pull/1). SHA Git do motor 39cb63065f3a2501f93d7f5f089034ab64e8d427 conferido com o arquivo local. Branch principal preservada. A interface integral e candidato de empacotamento Windows permanecem no ZIP local. Não foi realizada homologação de Windows, CI remota ou integração com jogos reais; contenção, dinâmica e pares com vértice compartilhado continuam fora do escopo. Próximo gate: validação independente e transferência da GUI integral.


## Evolução v0.7.0-alpha.1 — 21/12/2026 — rodadas 1/5 e 2/5
Núcleo publicado em branch candidata no [commit 065610b](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/commit/065610bd2a56781299bdac018c03f4499ea16292), mantendo main e V0.5 intactas. Contenção estática de cascas fechadas simples por ângulo sólido; autointersecções inclusive adjacentes; A* em grade XYZ com alternativas e regiões inacessíveis; CCD translacional esfera/esfera, esfera/AABB, AABB/AABB e triângulos/triângulos; auditoria cinemática de aceleração constante; investigação adaptativa com memória empírica persistida. Pacote privado recuperado da V0.4 (138 hashes conferidos), motor V0.5 reintegrado, 19 bancadas exercitadas em Chromium via HTTP local, seis verificações extras, zero erros JS. Regressão local Linux: 68/68 núcleo publicado, 120/120 cumulativa (casos sobrepostos entre baterias). 100 pares analíticos de cubos: zero divergências. Em dois mapas sintéticos não usados no treino, 20 campanhas por método de 80 ações: detecção de parede 19/20 uniforme, 20/20 adaptativo, 20/20 com memória. Média de ações até primeira falha entre detecções: 30,95 / 2,95 / 1. [Evolução, contratos e evidências](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/065610bd2a56781299bdac018c03f4499ea16292/docs/EVOLUCAO_V06_V07.md). Não equivale a homologação em jogos reais, navmesh contínua, solver físico completo ou aprendizado neural. Permanecem pendentes integração CERBERUS/alvos reais, validação Windows/macOS, instalador, atualização/rollback e PTSA integral. Interface completa, capturas e código de bancada mantidos no pacote privado. Registro histórico Word não alterado.


## Evolução v0.8.0-alpha.1 — 21/12/2026 — rodadas 3/5 e 4/5
Candidata publicada no [commit 11ed4a6](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/commit/11ed4a61d80f4fdaefcfafa4bb30eb8d10f892cc); main e candidatas anteriores preservadas. Recuperação da versão anterior com 207 hashes conferidos. Oito adaptadores de leitura e relatório JSON com hash, utilizando artefatos nativos de PLAYER, Studio Games, XODÓ, ORIGAMI (três máscaras), Mesa3D, ROBOFICINA e observações executadas pelo CAIN_Lab (1.200 observações). CINÉTICA: contrato sintético, sem modelo real. CERBERUS 0.3.0 recuperado: 10 contratos aprovados e 1 inválido rejeitado; gate de execução do consumidor/fornecedor ainda pendente. Achados de malha são revisáveis e não equivalem à falha do aplicativo. Regressão local: 120 anteriores + 12 novos = 132; Chromium 19 bancadas + 15 fluxos, zero erros JS; estresse HTTP 240/240 com 8 trabalhadores, p95 0,2586 s, 30 sessões SQLite e memória válida. EXE NSIS candidato (96.783.847 bytes), runtime Python 3.12.10 x64 embutido, instalação paralela de versões, update por novo EXE e rollback validado por manifesto. Extração 7-Zip e 3.054 hashes íntegros; SHA-256 EXE 1e99454209bd4b83682cc8b174d43afb75063be05426339a32f5964e8924bfb6. Teste efetivo Windows ainda não executado, macOS não homologado; não há assinatura/OTA. Próxima rodada: homologação Windows, E2E nos aplicativos, CERBERUS atual/PTSA e entrega final somente após comprovação. [Relatório e limitações](https://github.com/douglascorreacavasso/ARGOS-Investigador-e-Testador-de-Mundos-Virtuais/blob/11ed4a61d80f4fdaefcfafa4bb30eb8d10f892cc/docs/EVOLUCAO_V08.md). Interface integral, evidências e instalador no acervo privado; documento Word histórico não alterado.

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 3

1. Interface gráfica. Por quê: motor sem tela
2. Instalador
3. Conectores para PLAYER/Studio Games/XODÓ. Por quê: sem alvo não testa nada
4. CERBERUS (validador) ainda não existe. Por quê: previsto no README
5. Tema claro/escuro e seletor de temas. Por quê: conforto visual e acessibilidade em uso longo
6. Capturas de tela atualizadas no README. Por quê: quem chega ao repositório não vê o programa
7. Homologação final num Windows real. Por quê: o README declara que ainda não foi homologado

### Da análise da estrutura do código

1. **Alta.** Criar o GitHub Actions rodando o teste a cada envio. Por quê: Não há nenhum workflow; um erro só aparece quando alguém executa.
2. **Alta.** Fazer o primeiro conector com um jogo simples, como o Amor Explosivo. Por quê: O investigador ainda não tem um mundo real seu para testar.
3. **Média.** Fixar as 5 bibliotecas de requirements-v03.txt. Por quê: Nenhuma tem versão definida.
