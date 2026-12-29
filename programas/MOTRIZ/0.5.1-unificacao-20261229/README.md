# MOTRIZ 0.5.1 — unificação

Data: 29/12/2026.

[Implementação principal e publicação](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/pull/4), merge `e95f9c23c58d10f58f661233d8cf014d3cd79295`.

- Uma instalação canônica com o núcleo funcional anterior, biblioteca publicada e painel de federação, consulta de fontes e histórico independente somente leitura.
- Preserva a base ativa e o registro histórico sem misturar experiências, sem exportar dados privados e sem ativar motores por mera seleção.
- Homologação: 5/5 local; CI de unificação, CAIN R24 e instalador Windows (52516530701, 52516530711, 52516531382). Instalador Windows testado em atualização, reparo, bloqueio de downgrade e desinstalação com preservação de dados.
- Validação local do executável instalado: inicialização, página de federação HTTP 200, consulta histórica, prova sintética pública ECO e encerramento normal. Integridade SQLite conferida; registro histórico permanece inalterado. Registro de instalação único na versão 0.5.1; candidata redundante desinstalada.
- Bases, perfis e experiências privadas ficam exclusivamente no ambiente local. Nenhuma cópia permanente de repositório necessária.
