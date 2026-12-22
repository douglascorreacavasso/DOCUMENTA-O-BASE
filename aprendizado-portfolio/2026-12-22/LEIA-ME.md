# Portfólio de Douglas Corrêa Cavasso — motores de aprendizado especializados
## Rodada 1 · 22/12/2026
O inventário oficial DOCUMENTA-O-BASE contém 61 itens numerados e documentos de outros motores. A conta GitHub contém também repositórios históricos, dependências, forks e experimentos. Não assumir que todos são projetos ativos ou que tenham grafo de aprendizagem. As matrizes anexas cruzam os projetos próprios identificados com código, evidência e lacunas; algumas linhas são triagens de árvore e precisam de inspeção profunda. Há sobreposição entre grupos. Não contar linhas como número de projetos concluídos.

## Decisão de arquitetura
Preservar o grafo de experiências existente (estado, ação, resultado e contexto). Um motor especializado por objetivo usa passaporte de dados, treino separado por entidades/cenários, pesos ajustáveis e quando útil, módulos de capacidade dinâmica. MNEMOS coordena armazenamento, replay, retenção, deriva, versão e rollback; projetos com modelos pré-treinados adequados mantêm seu próprio motor. A arquitetura dinâmica é experimental, não uma promessa de melhora ou uma rede universal inteligente. Proibir uso do rótulo/resposta na entrada ou divisão de dados que mistura a mesma entidade, amostra ou experiência.

## Publicações efetivas
Branches candidatas, sem alteração das mains ou de instaladores:
- ORIGAMI: [Mesa de máscaras](https://github.com/douglascorreacavasso/ORIGAMI/tree/evolucao/mesa-mascaras-foto-v1) — VOTRA neural nativo, contorno, triangulação, RGB-D declarado e verificação CIS; 1f8c46a.
- VOTRA: [motor Depth Anything V2 Q4](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/tree/votra-depth-q4), 5a1c63c; 46 testes; inferência relativa de fotos reais, não treino de pesos.
- OCROTA: [contorno neural MLP e U²-NetP](https://github.com/douglascorreacavasso/OCROTA/tree/lab/contorno-neural-v1), db091f7; U2-NetP 97,85% IoU bruto em 18 controles vs GrabCut 100%, MLP 72,54% em outra reserva; não promovidos.
- OTA: [qualidade neural RGB-D](https://github.com/douglascorreacavasso/OTA/commit/6b118d32022a9bbb678abfa3b59d24de51acabf8), 6b118d3; rede experimental, 38,8% detecção dos erros restantes na reserva sintética, 4,55% na única cena real; uso apenas consultivo.
- Mesa3D: [aprendizado contextual de diagnóstico](https://github.com/douglascorreacavasso/Mesa3D/commit/aa574930a42caa187d0bc2a740c36032992a7a09), Brier .1602 vs .25 neutro em 40 casos sintéticos; 302 tests aprovados e 62 ignorados. Estatístico, sem controlar impressora.
- MOTRIZ: [aprendizado para triagem de contratos](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/tree/lab/aprender-triagem-contratos-v1), 729aa59, 16/16 resultados retrospectivos vs regra 15/16, regra melhor calibrada; amostra pequena de 12 projetos; não promovido.
- CIS: [aprendizado especializado de defeitos de recorte](https://github.com/douglascorreacavasso/CIS/tree/66ccabd880648f9010a4e372a320a9126f8f7bbc/experiencias/aprendizado-recortes-v1), em 240 sintéticos 120 defeitos detectados, zero falsos alarmes, regra local 116 defeitos; sem fotos reais homologadas.
- Analista de Marketing: [roteador de previsão agregada](https://github.com/douglascorreacavasso/Analista-de-Marketing/commit/b7f8619c7d6c12c37c321aec0f6c6be0b3c709b7), 55 testes, MAE 2,288 vs 4,259 baseline em 60 séries sintéticas reservadas; grafo estatístico real, sem afirmar que é neural.
- MNEMOS: [rede neural contextual e dinâmica](https://github.com/douglascorreacavasso/MNEMOS-Motor-de-Aprendizado-Cont-nuo/tree/experimento/aprendizado-neural-dinamico-v1), d647f30; 18 testes aprovados/1 ignorado; expansão 8→12 na observação 64, cap 32. Não venceu regra MRC na reserva cega, ambos candidatos reprovaram o gate.

## Próximas ondas de implementação (pendentes, não declaradas concluídas)
1. Projetos com grafo confirmado e fluxo testável: RIP, FOTON, Studio Games, Fábrica de Fórmulas, XODÓ, MRC, Pesquisador/CMP.
2. Motores científicos com código e dados acessíveis: HEUREKA, ARGOS, CAIN, CERBERUS etc. Validar fonte em revisão específica e resolver módulos nas branches/pastas oficiais existentes.
3. Restantes do inventário: checar se há grafo/objetivo legítimo, construir adaptadores/contratos e testar o modelo adequado. Não aplicar rede neural a projetos sem dado ou cuja regra já é melhor. Casos incertos precisam de fonte e casos de teste. Não inventar aprendizagem, nem promover candidatos que pioram.

A meta é cada projeto aplicável possuir um ciclo de experiência → característica → modelo → avaliação comparativa → versão/reversão; cada entrega deve identificar o que foi realmente executado. Não haverá instalação ou publicação em main automática com uma prova insuficiente.
