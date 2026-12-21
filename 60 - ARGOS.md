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
