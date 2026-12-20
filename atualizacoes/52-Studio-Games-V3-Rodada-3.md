# 52 — Studio Games V3 · Rodada 3 e instalador 0.4.1
**18/12/2026 · Autor: Douglas Corrêa Cavasso**

Complemento ao documento histórico `52 - Studio-Games.docx`, preservado sem alteração. Repositório: https://github.com/douglascorreacavasso/Studio-Games.

## Implementação
- Regras declarativas por eventos, condições E/OU e variáveis; ações com mensagens, bônus, derrota, definir e somar.
- RPG opcional: vida, dano, cura consumível, arma, armadura, recompensas, troca de itens em diálogos, indicadores de ataque/dano.
- Plataformas unidirecionais, rampas top-only e iluminação radial dinâmica 2D; fila de entradas entre ticks.
- PLAYER atualizado com o runtime original Studio e teste de importação RPG, mantendo ponte separada 3D.

## Evidência
- 323/323 na base anterior; 336/336 candidato; 343/343 na integração consolidada (Linux e Windows candidato ao instalador).
- [Execução gráfica do Studio](https://github.com/douglascorreacavasso/Studio-Games/actions/runs/50288039907/artifacts/17222386869): Chromium offline, bônus 20, duas gemas, variável de derrotas 1, zero erros.
- [Ponte PLAYER](https://github.com/douglascorreacavasso/PLAYER---criar-jogos/actions/runs/50288043993/artifacts/17220764690): vitória modelo anterior e combate RPG.
- [Instalador Windows x64 0.4.1 e relatório](https://github.com/douglascorreacavasso/Studio-Games/actions/runs/50288365505/artifacts/17221468630): instalação limpa, reparo/reinstalação, desinstalação, preservação do marcador de dados. Artefato ZIP SHA-256 406bc74c70c30a0f5aa085b18bce1c06e083cd9bf96a0cfaa73f130327f272c9.
- [Commit de consolidação do instalador](https://github.com/douglascorreacavasso/Studio-Games/commit/a25c62d30b455dedec94a126314f38d39710c52a) preservou as pontes de materiais e malhas. Teste do candidato anterior passou; novo build integrado em andamento.

## Limitações e continuidade
Não há certificação de IA de combate, física rígida inserida nas rampas ou sombras 2D físicas. A instalação foi validada no CI Windows, não no PC de Douglas. Autoatualização, assinatura, publicação durável fora de artefatos temporários e teste macOS/Linux nativo continuam pendentes. Não declarar Studio Games integralmente finalizado antes de fechar essas etapas.

## Publicação durável confirmada
[Release Windows v0.4.1](https://github.com/douglascorreacavasso/Studio-Games/releases/tag/v0.4.1) — EXE direto de 103.280.139 bytes, SHA-256 3b22db6cfdd341d5e368d80c26b5a3ca6a178de90203061505393030a1cf1b1a. [Homologação integrada](https://github.com/douglascorreacavasso/Studio-Games/actions/runs/50376907183) e [validação/publicação](https://github.com/douglascorreacavasso/Studio-Games/actions/runs/50377217009) aprovadas. [Captura real instalada](https://github.com/douglascorreacavasso/Studio-Games/releases/download/v0.4.1/studio-installed.png). O index foi atualizado para o EXE direto. Permanecem pendentes atualização automática, assinatura do binário e teste independente do usuário.


## Rodada 4 — recuperação e atualização verificável
Em 20/12/2026 foi publicada a [release Studio Games v0.4.2](https://github.com/douglascorreacavasso/Studio-Games/releases/tag/v0.4.2), EXE Windows x64 de 103.284.741 bytes e SHA-256 `fef713221506bc926d7b7c384f43a43107286d8b542b8ba3832aba924e8f0e4f`.

Implementado: recuperação de projetos 2D/3D com SHA-256, cópias válidas recentes, detecção de corrupção e restauração confirmada; verificação de nova versão, download em arquivo parcial, verificação de tamanho/hash e instalação manual. Não há execução automática nem assinatura Authenticode.

Resultados reais: 351/351 testes; prova de navegador restaurou RPG e workspace 3D após recarregar, sem erros; CI Windows instalou 0.4.1, preservou marcador de usuário, atualizou para 0.4.2, verificou recuperação, reparo e desinstalação. [Evidências da recuperação](https://github.com/douglascorreacavasso/Studio-Games/actions/runs/50631752845/artifacts/17368057641) e [publicação verificada](https://github.com/douglascorreacavasso/Studio-Games/actions/runs/50631980974).
