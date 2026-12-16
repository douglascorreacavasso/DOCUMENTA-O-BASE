# Estrutura de repositórios e fundação técnica V1.1

16/12/2026 — quatro aplicações independentes, nomes funcionais recomendados. O Marketron permanece gerente; não criar outro gerente.

| Repositório sugerido | Nome do programa | Identidade |
|---|---|---|
| `Pesquisador-de-Marketing` | Pesquisador de Marketing | lupa com três nós conectados, representando descoberta e padrões; #22D3EE |
| `Criador-de-Conteudo-de-Marketing` | Criador de Conteúdo de Marketing | quadro de imagem, lápis e brilho, representando composição criativa; #C084FC |
| `Publicador-de-Marketing` | Publicador de Marketing | plano de envio com três destinos, representando distribuição controlada; #34D399 |
| `Analista-de-Marketing` | Analista de Marketing | gráfico de barras e curva de evolução, representando evidências e aprendizado; #FBBF24 |

## Estrutura padrão de cada repositório
```
README.md / README_EN.md
index.html                 # portal de download, sem simular aplicativo web
LICENSE                    # escolher com o autor antes de distribuir
pyproject.toml / requirements.txt
app/
  __main__.py              # inicialização, diagnóstico e modo local
  core/                    # configuração, SQLite, migração, logs, política
  domain/                  # entidades e validação
  services/                # motores específicos da ficha
  adapters/                # arquivos, integrações opcionais e mocks
  interface/               # HTML/CSS/JS local ou janela desktop
  contracts/               # esquemas de entrada e saída
identidade_visual/         # icone.svg, logo.png, app.ico
documentos/                # arquitetura, manual, modo aula, relatórios
documentos/capturas/        # apenas capturas reais
tests/                     # unitários, integração, contratos, regressão
fixtures/                  # dados fictícios, sem segredos
ferramentas/                # build e diagnóstico
instaladores/               # script de build e atualização, rollback
.github/workflows/          # testes Linux/Windows e release verificável
```
Escolha inicial: Python 3.10+ ou versão suportada verificada, SQLite e interface desktop local, reaproveitando o padrão do Marketron. Não forçar uma tecnologia quando o repositório exigir outra por motivo demonstrado. API local apenas loopback, token de sessão não exposto em logs, limite de tamanho, validação de conteúdo, timeout e portas sem conflito; import/export de arquivos continua disponível.

## Bootstrap após criação dos repositórios
Copiar ficha individual e contrato comum; estabelecer identidade, README, código mínimo que realmente inicia, banco/migração, healthcheck, testes, modo aula inicial e CI. O ícone SVG e os ativos rasterizados devem ficar em identidade_visual; usar app.ico no executável PyInstaller e setup, logo.png na interface/splash; no Windows AppUserModelID exclusivo para agrupar janela e barra de tarefas. Não publicar instalador falso ou link sem release. Verificar ícone a 16, 24, 32, 48, 64, 128, 256 px, tela inicial, atalho, barra de tarefas e desinstalador. Cada aplicativo tem dados próprios; atualização preserva dados e rollback comprovado. Instalação limpa e reset explícito são operações distintas.

## Qualidade e evidências
Pipeline: lint/compile → testes unitários → integração com SQLite temporário → contrato e mock → regressão → build Windows → instalar em máquina limpa → validar atalho/ícone/atualização → release com hashes e changelog. Nenhum teste planejado conta como executado. Não exigir API real para suíte local; ensaios de rede autorizados em rodada separada. Guardar registros de aprendizado, versões, decisões e testes no especialista responsável, sem alegar treinamento neural inexistente.

## Identidade
Quatro símbolos originais, mesma linguagem de família (azul-noite, borda neon, pictograma distinto), paletas diferentes. Os SVG são fontes editáveis; PNG e ICO são ativos de distribuição. A identidade do Marketron original não é alterada. O vínculo ao binário depende da existência de cada repositório e de build validado.
