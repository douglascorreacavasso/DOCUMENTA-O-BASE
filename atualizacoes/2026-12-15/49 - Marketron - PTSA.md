# 49 — Marketron: adequação PTSA e Protocolo Universal

## Evidências da rodada
- Base: `d29fc9ce354195a6f111c3ce5cfae929d27389c6`.
- [Reorganização física](https://github.com/douglascorreacavasso/Marketron/commit/87811948d458bceaed202039ee2d65e60d3bc263): 53 arquivos realocados; 128/128 arquivos originais preservados por SHA de blob no commit de movimentação.
- A estrutura agrupa pacote de motores, núcleo, interface, integrações, biblioteca e identidade visual em `programa/`. Documentos, testes, manutenção e instaladores continuam separados.
- Conexões SQLite fechadas explicitamente após cada operação nos métodos do banco. Perfil instalado em %LOCALAPPDATA%\Marketron, separado de %LOCALAPPDATA%\Programs\Marketron. Não migrar automaticamente bancos portáteis.
- Receita Inno Setup com AppId estável, instalação por usuário, atualização, reparo e bloqueio de downgrade.
- Autoteste isolado verifica interface HTTP, API, M04 Redator, M05 Designer (arquivos de imagem válidos) e bloqueio de custos. Não publica anúncios nem acessa catálogos reais.
- [CI PTSA](https://github.com/douglascorreacavasso/Marketron/actions/runs/49488228974): 125 testes Python aprovados, teste Node da onda da narração e autoteste de fonte aprovados, compilação Windows aprovada. Validação do instalador em execução na última consulta; não confundir compilação com homologação.

## Limites
FFmpeg, WebView2 Runtime e programas externos opcionais não incluídos integralmente; GUI e máquina física, migração do perfil portátil e rollback integral pendentes. Não alterar o catálogo VA ou publicar anúncios para testar.
