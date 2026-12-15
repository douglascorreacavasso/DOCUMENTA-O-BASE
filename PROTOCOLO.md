# PROTOCOLO UNIVERSAL DE DESENVOLVIMENTO, HOMOLOGAÇÃO E ENTREGA DE SOFTWARE

**Revisão consolidada 15/12/2026 — padrão obrigatório de estrutura, instalação única, atualização e distribuição.**  
**Idealização e direção: Douglas Corrêa Cavasso.**  
**Repositório normativo:** DOCUMENTA-O-BASE.

> Este é o protocolo oficial para os projetos existentes e futuros do portfólio, atualmente organizado em 56 iniciativas. Não significa que todos já estejam homologados. A adequação dos projetos deve ser comprovada individualmente. A revisão preserva os 25 capítulos do texto encaminhado pelo autor e incorpora as normas de engenharia anteriores no Anexo A. As alterações de organização e instalação esclarecem as regras anteriores; não autorizam perda de funcionalidades, dados, histórico ou exceções aprovadas.

## Leitura rápida e precedência

| Tema | Seção |
|---|---|
| Classificação de produto e portal público | 4 e 4.3 |
| Estrutura de raiz, pastas, dados e migração | 5 e 5.1–5.6 |
| Instalador único por plataforma | 6 e 6.3 |
| Detecção, atualização, reparo e rollback | 7 e 7.1–7.5 |
| Homologação, evidências e checklist | 18–22 |
| Engenharia, contratos, motores, grafo e continuidade | Anexo A |

Em caso de conflito de nomenclatura ou distribuição, prevalecem as regras específicas desta revisão (capítulos 4–7); os demais requisitos continuam válidos. O pedido explícito mais recente do autor e as restrições de segurança, licença e compatibilidade orientam a aplicação. Uma exceção deve ser registrada, justificada e testada, nunca presumida.

## 1. Diretrizes gerais obrigatórias

A partir deste momento, todos os meus projetos, programas, sistemas, aplicativos e ferramentas deverão seguir integralmente as regras estabelecidas neste documento.

Este protocolo deverá ser aplicado tanto ao desenvolvimento de novos programas quanto à correção, atualização, ampliação e manutenção de projetos existentes.

O objetivo é garantir que todos os programas sejam profissionais, funcionais, intuitivos, didáticos, visualmente agradáveis, organizados e acessíveis, independentemente do nível de conhecimento técnico do usuário.

Nenhum programa deverá ser apresentado como finalizado enquanto possuir erros conhecidos, funcionalidades incompletas, problemas de instalação ou requisitos obrigatórios ainda não homologados.

## 2. Continuidade e preservação do desenvolvimento

Ao atualizar um projeto existente:

- Utilize sempre a versão mais recente como ponto de partida.
- Preserve todas as funcionalidades anteriormente desenvolvidas, corrigidas, testadas e aprovadas.
- Não remova funcionalidades sem justificativa técnica comprovada.
- Não substitua motores, mecanismos, fórmulas ou estruturas funcionais por versões inferiores ou simplificadas.
- Não reinicie desnecessariamente o desenvolvimento.
- Aplique melhorias de maneira incremental.
- Realize testes de regressão após cada alteração.
- Preserve os arquivos, configurações, preferências e dados anteriormente salvos pelos usuários.
- Mantenha mecanismos de recuperação e reversão de atualizações.

Cada nova versão deverá representar uma evolução real em relação à anterior, e não uma reconstrução que provoque perdas.

## 3. Integração obrigatória com o GitHub

Meu repositório principal de projetos está disponível em:

https://github.com/douglascorreacavasso

Antes de iniciar qualquer desenvolvimento:

- Verifique se o projeto já existe no meu GitHub.
- Identifique sua versão mais recente.
- Analise a estrutura, documentação, código e histórico de alterações.
- Utilize o repositório existente sempre que possível.
- Não crie repositórios duplicados desnecessariamente.

Caso o projeto já exista, atualize diretamente o respectivo repositório com todas as melhorias, correções, funcionalidades, documentações e demais arquivos necessários, respeitando as permissões e proteções existentes.

Todos os commits deverão possuir descrições claras e informativas.

A publicação deverá incluir:

- Código-fonte completo.
- Documentação atualizada.
- Página de apresentação.
- Capturas reais das telas.
- Arquivos necessários para execução.
- Instaladores compilados para as plataformas suportadas.
- Histórico de versões.
- Relatórios de testes.
- Instruções de instalação e utilização.

Utilize o GitHub Releases para disponibilizar instaladores e arquivos compilados, evitando armazenar arquivos binários excessivamente grandes diretamente no histórico do Git.

Nunca informe que uma atualização foi publicada sem verificar se ela realmente está disponível no GitHub.

## 4. Página INDEX obrigatória

Todos os projetos deverão possuir um arquivo `index.html` na raiz do projeto.

Essa página deverá funcionar como uma apresentação profissional do programa, contendo:

- Nome do programa.
- Logotipo.
- Identidade visual.
- Descrição do projeto.
- Objetivos.
- Principais funcionalidades.
- Benefícios para o usuário.
- Identificação do autor.
- Capturas reais das interfaces.
- Demonstrações de funcionamento.
- Requisitos mínimos.
- Sistemas operacionais compatíveis.
- Versão atual.
- Histórico de melhorias.
- Botões de download.
- Acesso à documentação.
- Acesso aos tutoriais.
- Link para o GitHub.
- Seletor de idioma.

A página deverá ser compatível com GitHub Pages e possuir design profissional, moderno, responsivo e organizado.

Todos os botões e links deverão ser efetivamente testados.

É proibido disponibilizar botões de download que direcionem para páginas inexistentes, arquivos ausentes ou links fictícios.

### 4.1. Programas de execução exclusivamente local

Quando o programa depender de execução local, a página INDEX deverá deixar essa característica explícita.

Ela deverá explicar:

- Por que o programa precisa ser executado localmente.
- Como instalar e executar.
- Quais recursos computacionais são necessários.
- Quais sistemas operacionais são compatíveis.
- Se existe necessidade de conexão com a internet.
- Se existe processamento local por CPU, GPU ou inteligência artificial.

Deverá disponibilizar opções claras de download para Windows, Linux e macOS, identificando as arquiteturas efetivamente suportadas.

Sempre que possível, deverá detectar automaticamente o sistema operacional do visitante e recomendar o instalador adequado, mantendo as demais opções disponíveis.

### 4.2. Programas compatíveis com celular

Quando o projeto possuir suporte para dispositivos móveis, a página INDEX deverá adaptar automaticamente seu layout para:

- Computadores.
- Notebooks.
- Tablets.
- Celulares Android.
- iPhones.
- Orientação vertical.
- Orientação horizontal.

Na parte superior da página deverá existir um botão destacado para baixar, instalar ou acessar o aplicativo, conforme a plataforma utilizada.

Quando tecnicamente adequado, disponibilize uma versão PWA, permitindo que o usuário instale o aplicativo diretamente pelo navegador.

Não confunda uma página responsiva com um aplicativo móvel nativo. Informe claramente qual tecnologia está sendo disponibilizada.

### 4.3. Classificação obrigatória antes de desenvolver ou empacotar

Cada projeto deve declarar no README, no documento principal e no manifesto de distribuição sua modalidade, plataformas, arquiteturas, versão e entrada operacional. A classificação evita que uma vitrine se transforme involuntariamente numa aplicação web ou que um jogo web seja bloqueado por um aviso desktop.

| Perfil | INDEX na raiz | Distribuição e entrada do usuário |
|---|---|---|
| Desktop exclusivamente local | Vitrine, aviso explícito de uso em computador e botão de download em destaque; não inicia o backend | Um instalador por plataforma/arquitetura compatível, que instala ou atualiza; depois, atalho do aplicativo |
| Web / internet / celular | Página responsiva e acesso ao produto real | Acesso direto por URL; PWA instalável quando adequada; aplicativo nativo apenas se efetivamente oferecido |
| Híbrido / multimodal (computador e celular) | Escolha clara entre baixar desktop, acessar web/PWA ou conectar ao PC | Instalador único para desktop; canal móvel explicitamente separado e testado |
| Biblioteca, motor técnico, acervo ou repositório documental | Apresentação e documentação, com index quando cabível ao escopo | Sem instalador de usuário final quando não existe aplicativo; justificar a não aplicabilidade. Não inventar um executável |

Para híbridos, não confundir edição web independente com acesso remoto à instalação do computador. Quando houver PIN/QR, preservar sessão, expiração, autenticação, origem correta, consentimento e isolamento dos dados. O QR não deve levar à edição pública quando a intenção for controlar a sessão local. Não expor serviços locais à internet automaticamente.

A detecção de SO é uma recomendação de interface, não uma garantia de arquitetura. Oferecer alternativas manuais. Em celular, a vitrine de um desktop explica a limitação; não oferece EXE como instalável no telefone. Em produtos web aprovados, manter o acesso móvel funcional e não redirecionar para aviso desktop.

## 5. Organização obrigatória dos arquivos

A estrutura do projeto deverá ser limpa, lógica, modular e profissional.

A raiz do pacote distribuído deverá permitir que qualquer usuário encontre imediatamente os arquivos necessários para executar ou instalar o programa.

Utilize uma estrutura semelhante à seguinte, adaptando-a às necessidades reais do projeto:

**Raiz do projeto:**

- `index.html` — página principal.
- `README.md` — apresentação e documentação do GitHub.
- `Instalar_Windows.exe` — único instalador compilado de entrada para o pacote Windows padrão; instala, atualiza, repara ou abre conforme o estado detectado.
- `Instalar_Linux.deb`, `Instalar_Linux.rpm` ou formato nativo equivalente — um pacote de instalação por variante Linux efetivamente suportada, distribuído separadamente.
- `Instalar_macOS.pkg` ou `.dmg` com o aplicativo apropriado — um pacote por variante macOS efetivamente suportada, distribuído separadamente.
- `Executar.exe` — executável direto para Windows somente em distribuição portátil opcional e separada; nunca um segundo caminho concorrente de instalação na entrega padrão.
- `src/` — código-fonte.
- `documentos/` — documentação consolidada.
- `assets/` — imagens, ícones, fontes e recursos visuais.
- `instaladores/` — código e recursos de geração dos instaladores.
- `runtime/` — dependências de execução incorporadas, quando necessárias.
- `testes/` — testes automatizados e ferramentas de validação.
- `tutoriais/` — materiais didáticos.
- `capturas/` — imagens reais das interfaces.
- `config/` — arquivos de configuração.
- `logs/` — registros técnicos.
- `scripts/` — automações e ferramentas auxiliares.
- `LICENSE` — licença aplicável ao projeto.

A estrutura do repositório de desenvolvimento poderá ser diferente da estrutura do pacote final de distribuição, desde que o usuário receba todos os arquivos necessários.

Não deixe arquivos temporários, códigos abandonados, dependências desnecessárias ou versões antigas duplicadas desorganizando o projeto.

### 5.1. Raiz do repositório: padrão oficial

A raiz deve permanecer reconhecível e limpa. Para projetos desktop, os dois itens principais para o usuário são o **index.html** e o **instalador oficial**. O README e os arquivos de metadados são de apoio. Não espalhar inicializadores, instaladores antigos e pastas de código de maneira que o usuário tenha de descobrir o que executar.

Estrutura de referência para novos projetos (nomes em português sem espaços nas pastas técnicas, com exceção de convenções obrigatórias da tecnologia):

```text
NomeDoProjeto/
├── index.html                   # vitrine ou portal conforme o perfil
├── Instalar_Windows.exe         # binário real quando apto a Git; ver 5.2
├── README.md                    # PT-BR e acesso a EN
├── LICENSE
├── CHANGELOG.md                 # histórico único, recente primeiro
├── AGENTS.md                    # orientações aos mantenedores/IA
├── projeto.json                 # identidade estável, modalidade e caminhos
├── release.json                 # versão, plataformas e downloads verificados
├── .gitignore
├── .gitattributes
├── .github/workflows/           # CI e homologação por plataforma
├── src/                         # código, motores, módulos, interface, entradas
│   ├── core/
│   ├── motores/
│   ├── interface/
│   └── integracoes/
├── web/                         # código web/PWA quando aplicável
├── assets/                      # ícones, imagens, fontes e recursos autorizados
├── config/                      # padrões e exemplos SEM credenciais
├── idiomas/                     # catálogos pt-BR e en, ou equivalente
├── documentos/                  # manual, arquitetura e homologação consolidados
├── tutoriais/                   # ajuda e conteúdos didáticos
├── capturas/                    # capturas reais, datadas e vinculadas à versão
├── instaladores/               # fonte, receitas, manifestos e recursos de build
├── runtime/                     # runtime redistribuível quando necessário
├── testes/                      # unitários, integração, E2E, regressão e instalação
├── scripts/                     # ferramentas internas de desenvolvimento
├── logs/                        # apenas exemplos sanitizados ou referência
└── dist/                        # saída de build local/CI; não versionar binários
```

Esta árvore é o padrão de organização, não uma ordem para criar pastas vazias ou renomear todo projeto existente. Projetos podem usar app/, packages/, docs/, tests/ ou convenções equivalentes exigidas por seus frameworks; registrar a correspondência no manifesto e manter um único caminho ativo de cada recurso. A pasta documentos é a referência documental obrigatória; se docs já existe, consolidar ou manter redirecionamento válido após migração aprovada, sem cópias divergentes.

### 5.2. Raiz da entrega ao usuário: regra do executável único

O pacote de cada plataforma é autossuficiente dentro dos requisitos declarados. No Windows, disponibilizar um único arquivo executável de instalação (preferencialmente Instalar_Windows.exe), que o usuário pode baixar e clicar diretamente, sem extrair manualmente o código-fonte. Recursos incorporados ou dependências devem ser resolvidos pelo próprio instalador. Se houver ZIP de distribuição, sua raiz deve apresentar o mesmo instalador e o index; nunca obrigar a navegar por subpastas para encontrar a entrada correta.

```text
Entrega-Windows-x64/
├── index.html
└── Instalar_Windows.exe
```

Manual de instalação e checksum podem acompanhar a entrega, mas não devem ser passos adicionais. Após instalar, o aplicativo real é aberto pelo próprio instalador ou por atalho no menu Iniciar/desktop. Seus executáveis internos, desinstalador, DLLs e componentes não contam como instaladores adicionais expostos na raiz da entrega.

A regra vale para cada plataforma e arquitetura; não existe obrigação de um mesmo EXE funcionar nativamente em Windows, Linux e macOS. Cada opção oferecida no INDEX aponta para o artefato apropriado, sem duplicar instalador de atualização. Uma versão portátil opcional e explicitamente separada preserva a possibilidade de uso direto descrita em 6.1.

No GitHub, manter o instalador Windows oficial na raiz quando o binário puder ser armazenado de modo adequado e autorizado. Para artefatos grandes, usar GitHub Releases conforme o capítulo 3, com link de download direto no index da raiz e manifesto apontando para o binário real; a entrega baixada mantém a raiz simples. Nunca criar arquivo vazio, atalho disfarçado, EXE fictício ou duplicação do binário só para satisfazer a árvore. Caso a política/tamanho do Git impeça a presença física do instalador na raiz do repositório, registrar explicitamente essa exceção de armazenamento, sem dispensar a existência do instalador real na distribuição. Não publicar versão de produção sem instalador homologado.

### 5.3. Separação entre desenvolvimento, distribuição e instalação

| Área | Deve conter | Não deve conter |
|---|---|---|
| Repositório de desenvolvimento | Código, dependências declaradas, testes, receitas de build, documentação e recursos autorizados | Dados privados, segredos, ambientes virtuais, caches, temporários, várias cópias ativas do mesmo projeto |
| Distribuição / Release | Instalador final, versão, plataforma/arquitetura, notas, hash, licença e instruções | Compiladores, scripts de geração como entrada do usuário, fontes desnecessários, logs privados |
| Diretório instalado | Aplicativo, runtime, recursos, manifesto, desinstalador gerenciado | Banco de dados e projetos do usuário misturados a binários substituíveis |
| Dados do usuário | Configurações, projetos, bancos, preferências, credenciais em cofre apropriado e backups | Código de build, atualização não validada e conteúdo enviado ao GitHub sem autorização |

Exemplos de destinos: Windows por usuário em %LOCALAPPDATA%/Programas/<Produto> (binários) e %LOCALAPPDATA%/<Produto>/dados (dados), ou Program Files quando instalação por máquina for necessária; macOS em Applications e ~/Library/Application Support/<Produto>; Linux por pacote nativo ou diretório local escolhido, com dados em XDG_DATA_HOME e configuração em XDG_CONFIG_HOME. Preservar o caminho e identificador de instalações anteriores compatíveis; não forçar mudança de pasta nem duplicar instalações. A separação é lógica e deve respeitar a política da plataforma.

### 5.4. Conteúdo e identificação de cada pasta

- src: código ativo, módulos, motores e interfaces; entradas bem definidas, sem cópias antigas executáveis concorrentes. Quando houver múltiplos clientes, declarar seus contratos.
- web: PWA, interface web e serviço local quando pertinente; separar site estático do backend, sem credenciais e rotas privadas públicas. O index da raiz continua o portal.
- assets: fonte dos ícones e variações para janela, barra de tarefas, atalhos, instalador, favicon e celular, com origem/licença. Recursos grandes e modelos de IA ficam versionados por referência, hash e licença quando distribuídos à parte.
- documentos: documento principal, manual, arquitetura, histórico e relatório de homologação; materiais históricos preservados no Git ou em acervo identificado. Não multiplicar LEIA-ME e manuais contraditórios.
- instaladores: scripts e recursos de compilação exclusivos de manutenção; instalador final é resultado do pipeline, não esses scripts. Segredos de assinatura jamais no Git.
- runtime e config: dependências de execução redistribuíveis e padrões sem dados pessoais. Instalação de dependências automática com versões, integridade, licenças e mensagens claras.
- testes, tutoriais e capturas: casos reproduzíveis, exercícios reais, capturas datadas, evidência e estado de aprovação; separar sintético de execução nativa.
- scripts, dist, logs e caches: ferramentas internas, saída de compilação e diagnóstico. .gitignore deve excluir arquivos regeneráveis, venv, node_modules, caches, gravações privadas, dumps, credenciais e arquivos de usuário. Não excluir artefatos normativos inadvertidamente.

### 5.5. Manifestos e fonte única de versão

Manter projeto.json (ou equivalente documentado) com product_id/AppId estável, nome, autor, modalidade, versão, canal, caminhos de fonte/interface/dados, plataformas/arquiteturas, entrypoint e exceções. release.json (ou manifesto equivalente) registra tag, commit, versão, nome do instalador por plataforma, tamanho, SHA-256, assinatura quando aplicável, URL real, estado de homologação e requisitos. Não incluir segredos. A versão deve coincidir no instalador, aplicativo, tela Sobre, README, index, changelog e Release. Link ausente ou build não homologado fica explicitamente indisponível.

A automação deve produzir os manifestos a partir da versão real; não inventar tamanho, hash, compatibilidade ou download. Para projetos não desktop, indicar a URL operacional e política de cache/atualização compatível com a plataforma. Validar caminhos relativos e diferenças de maiúsculas/minúsculas no Linux/GitHub Pages.

### 5.6. Adequação de projetos existentes sem regressões

1. Inventariar árvore, versão ativa, instalação existente, AppId, caminhos de dados, dependências, referências HTML e scripts, testes e contratos. Identificar arquivos órfãos e duplicados antes de alterar.
2. Classificar modalidade e registrar desvios do padrão. Distinguir código de origem, distribuição, histórico e dados privados.
3. Planejar mapeamento origem → destino, revisar autorização, preservar versão e backup. Não apagar arquivos históricos ou mover pastas ativas de forma indiscriminada.
4. Ajustar imports, caminhos, CI, assets, iconografia, inicializador, index, documentação e links de download conjuntamente. Preservar formato de dados, compatibilidade e atalhos aprovados.
5. Construir um instalador único usando o identificador existente; migrar em ambiente isolado. Testar instalação limpa, atualização sobre a versão real anterior, preservação, rollback, execução e regressões.
6. Publicar somente com evidência, registrar diferenças, manter histórico recuperável e atualizar a documentação central. Candidatos incompletos permanecem identificados como experimentais.
7. Se o projeto tiver exceção justificada (web/PWA, híbrido, motor, biblioteca, acervo), validar seu contrato específico e não impor instalador desktop artificial.

A reorganização é uma melhoria de engenharia, não motivo para reconstruir projetos, reduzir catálogos ou retirar recursos aprovados.

## 6. Executáveis e instaladores multiplataforma

Todos os programas desktop deverão possuir instaladores funcionais para:

- Windows.
- Linux.
- macOS.

Considere as arquiteturas de cada plataforma, incluindo x64 e ARM64, conforme a compatibilidade técnica do programa.

Para Windows, priorize o funcionamento em Windows 10 e Windows 11 nas versões e arquiteturas declaradas como suportadas.

O usuário não deverá precisar possuir conhecimentos de programação para instalar ou executar o programa.

### 6.1. Execução direta

Sempre que tecnicamente possível, disponibilize uma versão portátil que permita executar o programa sem instalação.

No pacote Windows portátil opcional, o executável principal deverá estar na raiz, acompanhado das dependências necessárias. Essa distribuição é distinta do instalador padrão e claramente rotulada; o aplicativo instalado é acessível por atalho.

O objetivo é que o usuário que já baixou o pacote possa simplesmente clicar no executável e utilizar o programa.

### 6.2. Dependências

O usuário final não deverá precisar instalar manualmente ferramentas de desenvolvimento como:

- Python.
- Node.js.
- PyInstaller.
- Inno Setup.
- Compiladores.
- Gerenciadores de pacotes.
- Bibliotecas de desenvolvimento.
- Ferramentas utilizadas exclusivamente para gerar o instalador.

Essas ferramentas deverão ser utilizadas durante o processo de desenvolvimento e compilação, não transferidas como responsabilidade ao usuário final.

Sempre que possível, incorpore ao pacote todas as dependências de execução necessárias.

Quando alguma dependência externa for inevitável, o instalador deverá detectá-la, explicar sua necessidade e oferecer um procedimento seguro de instalação.

O processo deverá possuir alternativas compatíveis e mensagens claras em caso de falha.

Não entregue um script de compilação como se fosse um instalador final.

### 6.3. Um instalador oficial, sem fluxo paralelo de atualização

Todo aplicativo desktop deve ter um único artefato de instalação padrão por plataforma/arquitetura. Para Windows, o usuário baixa o EXE compilado, abre-o e o próprio assistente resolve a instalação, atualização, reparo ou abertura. Não distribuir simultaneamente um Instalar.exe, Atualizar.exe e vários BAT como caminhos obrigatórios. O mecanismo interno de desinstalação e o launcher fazem parte do produto instalado, não são escolhas adicionais de instalação.

Priorizar pacote completo com runtime incorporado, quando tecnicamente e legalmente possível, e execução offline após a instalação. Se forem inevitáveis downloads de WebView2, runtime, modelo de IA ou outro componente, o instalador deve explicar, verificar origem e integridade, indicar progresso, lidar com interrupções e oferecer retomada/reparo. Nenhum download oculto ou requisito manual de ambiente de desenvolvimento. Nunca afirmar que um bootstrap online é um pacote offline autossuficiente.

No Linux/macOS, usar artefato nativo apropriado, com instalação guiada conforme a plataforma. Cada plataforma/arquitetura declarada exige build e validação próprios. Se não houver suporte aprovado, indicar indisponibilidade e registrar pendência; não usar um instalador Windows como substituto. A exceção web/móvel/híbrida segue 4.3.

## 7. Sistema profissional de instalação e atualização

Todos os instaladores deverão possuir interface gráfica profissional, agradável e intuitiva.

O instalador deverá apresentar:

- Logotipo e identidade visual do programa.
- Nome e versão.
- Tela de boas-vindas.
- Escolha de idioma.
- Verificação de compatibilidade.
- Verificação de dependências.
- Verificação de espaço disponível.
- Escolha do local de instalação.
- Barra de progresso.
- Descrição das etapas em andamento.
- Mensagens claras de sucesso ou falha.
- Opção de criação de atalho na área de trabalho.
- Opção de criação de atalho no menu do sistema.
- Sistema de desinstalação.
- Registro de instalação.

### 7.1. Detecção de versões existentes

Antes de instalar, o sistema deverá verificar se o programa já está instalado.

Caso não esteja instalado, deverá realizar uma instalação completa.

Caso exista uma versão anterior compatível, o mesmo instalador deverá identificar automaticamente o programa e selecionar atualização como fluxo padrão, apresentando versão atual, versão de destino, componentes e preservação de dados. Após confirmação, atualizar na instalação existente, sem exigir outro executável, desinstalação prévia ou reinstalação manual. Não criar uma segunda instalação.

Caso a versão instalada já seja a mais recente, deverá informar que não existem atualizações disponíveis e oferecer, quando aplicável, opções de reparo ou execução.

### 7.2. Atualização segura

Durante uma atualização:

- Preserve os dados do usuário.
- Preserve configurações e preferências.
- Preserve projetos e arquivos salvos.
- Atualize os componentes necessários.
- Realize backup dos dados relevantes.
- Verifique a integridade dos novos arquivos.
- Permita restaurar a versão anterior em caso de falha.
- Evite criar instalações duplicadas.
- Impeça atualizações incompatíveis.

Ao finalizar com sucesso, o instalador deverá abrir automaticamente o programa, oferecendo ao usuário a opção de desativar essa ação.

### 7.3. Fluxo obrigatório de decisão do instalador

| Estado verificado | Ação do mesmo instalador |
|---|---|
| Programa ausente | Instalação completa, escolha de pasta, idioma e atalhos |
| Versão instalada inferior e compatível | Atualização in-place com confirmação, backup, migração e verificação |
| Mesma versão íntegra | Informar que já está atualizada; abrir ou reparar sob escolha |
| Versão instalada superior | Não fazer downgrade automático; informar a situação e preservar instalação |
| Instalação incompleta/corrompida | Diagnosticar, reparar ou recuperar sem apagar dados |
| Mais de uma instalação ou conflito de escopo | Identificar e oferecer resolução segura; não adivinhar qual excluir |
| Aplicativo em execução | Solicitar salvamento/fechamento seguro e respeitar cancelamento |
| Arquitetura, SO, canal ou esquema incompatível | Bloquear operação destrutiva; explicar requisito e alternativa |

O reconhecimento deve usar identificador estável, registros nativos, manifesto e versão, caminho, arquitetura, escopo de usuário/máquina e integridade. Não confundir programas com nomes semelhantes. Comparar versões numericamente/semanticamente, incluindo canais beta/stable; não comparar apenas texto. Não executar binário desconhecido para descobrir a versão. Detectar instalação legada pelos marcadores reais existentes e registrar a migração compatível.

### 7.4. Atualização transacional e recuperação

Ordem mínima: verificar pacote e compatibilidade → obter trava exclusiva → apresentar plano → aguardar encerramento seguro do aplicativo → conferir espaço e permissões → backup verificável → preparar arquivos em área temporária → migrar dados em cópia quando necessário → substituir componentes de forma recuperável → health check sem efeitos externos → registrar versão e sucesso → liberar trava e oferecer abertura.

Em caso de erro, falta de energia ou cancelamento, o diário de instalação permite diagnosticar a etapa e restaurar binários e dados compatíveis. Não declarar sucesso antes do health check. Manter backup da versão anterior por política de retenção explícita; nunca remover dados de usuário automaticamente. Desinstalação deve preservar projetos/configurações por padrão, com opção separada e confirmação inequívoca para exclusão. Não sobrescrever chaves API, preferências, bancos, históricos ou projetos; migrar esquema com teste de compatibilidade e rollback. Não prometer atomicidade entre volumes ou bancos sem mecanismo real.

As atualizações podem substituir todos os binários necessários ou somente componentes alterados, conforme o formato; o resultado deve ser uma única instalação coerente. O instalador deve registrar versão anterior/nova, etapas, erros, localização de backup e verificação final, sem registrar segredos. Progresso percentual real por etapa; usar estado indeterminado quando a duração não puder ser medida.

### 7.5. Atualizações pelo aplicativo e origem dos pacotes

Quando houver menu Configurações → Atualizações, ele deve consultar versão, canal e disponibilidade, apresentar notas, tamanho e origem, e oferecer baixar e executar o mesmo instalador oficial com autorização. É a mesma rota de atualização, não um segundo produto. Oferecer atualização offline mediante pacote válido quando possível. Nunca executar script remoto arbitrário ou desabilitar proteções do sistema.

Validar checksum e assinatura quando aplicável a partir de metadados confiáveis, antes de executar. Arquivo incompatível, corrompido ou sem origem comprovável é rejeitado. Caso o produto seja não assinado, informar de forma transparente; não instruir a ignorar alertas de segurança. Evitar elevação desnecessária de privilégios. Manter identidade visual e progresso consistentes na instalação inicial e na atualização.

## 8. Identidade visual obrigatória

Todos os programas deverão possuir identidade visual própria, coerente com sua finalidade.

Isso inclui:

- Logotipo exclusivo.
- Ícone do programa.
- Paleta de cores.
- Tipografia adequada.
- Componentes visuais padronizados.
- Identidade visual do instalador.
- Identidade visual da página INDEX.
- Identidade visual da documentação.

O ícone deverá aparecer corretamente:

- No arquivo executável.
- No instalador.
- Nos atalhos.
- Na barra de tarefas ou dock do sistema operacional.
- Na janela principal.
- Na página do projeto.
- No favicon do navegador.
- No aplicativo móvel, quando aplicável.

Não utilize ícones genéricos de linguagens de programação como identidade final do software.

## 9. Qualidade e organização das interfaces

Todas as telas deverão passar por revisão visual rigorosa antes da entrega.

As interfaces deverão ser:

- Bonitas.
- Modernas.
- Profissionais.
- Dinâmicas.
- Intuitivas.
- Responsivas.
- Organizadas.
- Acessíveis.
- Coerentes entre si.
- Adequadas à finalidade do programa.

Verifique obrigatoriamente:

- Alinhamento dos elementos.
- Espaçamentos.
- Contraste.
- Tamanho das fontes.
- Legibilidade.
- Sobreposição de menus.
- Botões escondidos.
- Elementos cortados.
- Barras de rolagem.
- Redimensionamento das janelas.
- Funcionamento em tela cheia.
- Comportamento em diferentes resoluções.
- Navegação por teclado.
- Estados de carregamento.
- Mensagens de erro.
- Confirmações de ações importantes.

Evite telas estáticas, vazias, improvisadas ou com aparência de protótipo, quando a proposta for entregar um produto final.

Nenhuma funcionalidade deverá estar representada por um botão meramente ilustrativo ou sem implementação real.

## 10. Responsividade e utilização em dispositivos móveis

Para os programas que possuírem suporte móvel, a interface deverá ser especificamente adaptada para utilização em telas sensíveis ao toque.

Não será suficiente apenas reduzir o tamanho da interface de computador.

Deverão ser considerados:

- Gestos de toque.
- Toque prolongado.
- Zoom por gesto.
- Rolagem.
- Menus adaptativos.
- Botões com tamanho adequado.
- Teclado virtual.
- Rotação da tela.
- Tela cheia.
- Orientação vertical e horizontal.
- Consumo de memória.
- Desempenho em dispositivos menos potentes.
- Adaptação de painéis e ferramentas.

Quando houver ambientes 3D, editores, diagramas ou áreas de manipulação, adapte também seus controles para dispositivos móveis.

## 11. Sistema obrigatório de ajuda e tutoriais

Todos os meus programas possuem dois objetivos fundamentais:

1. Facilitar a vida de quem já conhece o assunto.
2. Ensinar de maneira didática quem ainda não possui conhecimento sobre o assunto ou sobre o funcionamento do programa.

Portanto, todos os programas deverão possuir um sistema interno de aprendizagem.

Deverá existir um botão de ajuda, tutorial ou aprendizagem, acessível a partir das principais telas.

Esse sistema deverá explicar:

- O que é o programa.
- Qual é sua finalidade.
- Para quem ele foi desenvolvido.
- Como começar.
- Como utilizar cada ferramenta.
- Como utilizar cada funcionalidade.
- Exemplos práticos.
- Procedimentos passo a passo.
- Conceitos fundamentais relacionados ao assunto.
- Erros comuns.
- Como corrigir problemas.
- Boas práticas.
- Funcionalidades avançadas.

Sempre que adequado, inclua:

- Tutoriais interativos.
- Modo aula.
- Demonstrações animadas.
- Exercícios guiados.
- Exemplos prontos.
- Desafios de aprendizagem.
- Ambientes de treinamento.
- Modo aula em formato de jogo.
- Indicadores de progresso.
- Explicações sobre os fundamentos técnicos e históricos do assunto.

O sistema de aprendizagem deverá utilizar as funcionalidades reais do programa e não apenas apresentar textos genéricos.

## 12. Explicação obrigatória de todos os botões

Todos os botões, ícones, ferramentas e controles deverão possuir explicações contextuais.

Ao posicionar o cursor sobre um elemento, deverá aparecer uma pequena descrição, também conhecida como tooltip, informando:

- Nome da ferramenta.
- Sua função.
- Atalho de teclado, quando existir.
- Informação complementar relevante.

Em dispositivos móveis, essa explicação deverá estar acessível por toque prolongado, botão de informação ou outro mecanismo equivalente.

Nenhum usuário deverá precisar adivinhar a função de um ícone.

## 13. Suporte obrigatório a idiomas

Todos os programas deverão disponibilizar, no mínimo:

- Português do Brasil.
- Inglês.

O idioma nativo e padrão deverá ser português do Brasil.

A seleção de idioma deverá estar disponível nas configurações e, quando adequado, na primeira execução.

A tradução deverá abranger:

- Menus.
- Botões.
- Mensagens.
- Alertas.
- Configurações.
- Tutoriais.
- Instaladores.
- Documentação.
- Página INDEX.
- Mensagens de erro.
- Informações contextuais.

Utilize uma estrutura de internacionalização que permita adicionar outros idiomas futuramente sem reescrever o programa.

A codificação dos arquivos deverá ser revisada para evitar problemas com acentos, cedilhas e caracteres especiais.

Priorize UTF-8.

## 14. Qualidade e documentação do código-fonte

Todo o código deverá ser organizado, modular, legível e devidamente comentado.

Os comentários deverão explicar principalmente:

- Finalidade de cada módulo.
- Responsabilidades dos componentes.
- Regras de negócio.
- Fórmulas utilizadas.
- Algoritmos relevantes.
- Entradas e saídas.
- Dependências.
- Tratamento de erros.
- Integrações.
- Decisões arquiteturais.
- Restrições técnicas.

Evite duplicações desnecessárias, comentários inúteis e estruturas excessivamente complexas.

O projeto deverá permitir que outro desenvolvedor ou outra IA compreenda sua arquitetura e consiga dar continuidade ao desenvolvimento sem reconstruir tudo desde o início.

Não inclua senhas, tokens, chaves privadas ou credenciais diretamente no código-fonte ou no GitHub.

## 15. Documentação consolidada

Todos os projetos deverão possuir uma pasta denominada `documentos`.

A documentação deverá ser completa, porém consolidada e organizada, evitando a criação excessiva de documentos separados para cada pequena atualização.

Deverá existir um documento principal contendo:

- Apresentação do projeto.
- Identificação do autor.
- Objetivos.
- Histórico de desenvolvimento.
- Arquitetura.
- Tecnologias utilizadas.
- Funcionalidades.
- Motores e mecanismos.
- Regras e fórmulas, quando aplicáveis.
- Estrutura dos arquivos.
- Instruções de instalação.
- Manual de utilização.
- Explicação das interfaces.
- Tutoriais.
- Requisitos técnicos.
- Histórico de versões.
- Testes realizados.
- Correções aplicadas.
- Solução de problemas.

### 15.1. Histórico de versões

Não crie um documento separado para cada versão do programa.

Mantenha o histórico consolidado em um único documento, atualizado continuamente.

A organização deverá seguir ordem cronológica decrescente:

- Versão mais recente primeiro.
- Versões anteriores em seguida.
- Histórico inicial por último.

Cada versão deverá registrar suas funcionalidades, correções, melhorias, alterações técnicas e resultados de homologação.

### 15.2. Documentação visual

Todas as principais telas do programa deverão possuir capturas reais acompanhadas de explicações.

As imagens deverão demonstrar:

- Localização das ferramentas.
- Finalidade dos botões.
- Funcionamento das funcionalidades.
- Etapas dos procedimentos.
- Exemplos de utilização.
- Resultados esperados.

Sempre que necessário, utilize setas, numerações e destaques visuais para facilitar a compreensão.

Não utilize imagens fictícias como comprovação de funcionalidades implementadas.

## 16. Documentação obrigatória do GitHub

O arquivo README do GitHub deverá ser profissional, completo, visualmente organizado e disponibilizado em português e inglês.

Deverá conter:

- Nome e logotipo do projeto.
- Apresentação.
- Identificação do autor.
- Objetivos.
- Principais funcionalidades.
- Capturas reais das telas.
- Demonstrações.
- Tecnologias utilizadas.
- Compatibilidade.
- Requisitos.
- Instruções de instalação.
- Links de download.
- Instruções de utilização.
- Acesso aos tutoriais.
- Histórico de versões.
- Licença.
- Informações de suporte.

Todos os links, imagens e referências deverão funcionar corretamente.

O README deverá ser atualizado juntamente com o programa, e não permanecer descrevendo versões antigas.

## 17. Identificação e autoria dos projetos

Todos os meus projetos deverão apresentar os devidos créditos de autoria.

**Idealização e desenvolvimento do projeto: Douglas Corrêa Cavasso.**

Quando aplicável, poderá ser acrescentada a informação:

*Desenvolvido com apoio de ferramentas de inteligência artificial.*

A identificação deverá estar presente:

- Na página INDEX.
- Na documentação.
- No README do GitHub.
- Na tela Sobre.
- Nos créditos do programa.
- No instalador, quando adequado.

Também deverão ser respeitadas as licenças e atribuições de bibliotecas, recursos e componentes de terceiros.

## 18. Testes rigorosos e homologação obrigatória

Antes de qualquer entrega final, o programa deverá passar por uma revisão rigorosa de todos os requisitos estabelecidos neste protocolo.

A homologação deverá utilizar testes reais e evidências verificáveis.

Deverão ser realizados, conforme aplicável:

### Testes funcionais

- Todas as funcionalidades.
- Todos os botões.
- Todos os menus.
- Todas as configurações.
- Todos os atalhos.
- Todos os tutoriais.
- Todos os processos de salvamento.
- Importação e exportação.
- Integrações.
- Recuperação de dados.

### Testes de instalação

- Instalação em ambiente limpo.
- Instalação sem ferramentas de desenvolvimento previamente instaladas.
- Instalação sobre versões anteriores.
- Atualização.
- Reinstalação.
- Reparo.
- Desinstalação.
- Abertura automática após instalação.
- Detecção de dependências.
- Recuperação em caso de falha.
- Preservação dos dados existentes.

### Testes adicionais de estrutura e instalação única

- Raiz do repositório e da distribuição conforme 5.1–5.2; index e instalador oficial identificáveis sem procurar em subpastas.
- Um único instalador de entrada por variante; links apontam para arquivos reais, versão e hash correspondem ao manifesto.
- Detecção de instalação anterior pelo identificador correto; atualização no mesmo caminho, sem segunda instalação e sem desinstalação manual.
- Versão igual, superior, incompleta, arquitetura incorreta, conflito de escopo, aplicativo aberto, falta de espaço, acesso negado e dependência ausente.
- Interrupção de download, cancelamento, falha durante migração, reinício durante atualização, recuperação e rollback com dados reais de teste preservados.
- Comparação antes/depois de arquivos, configurações, projetos, banco, atalhos, ícone e versão; verificar que atualização não muda indevidamente credenciais.
- Desinstalação sem perda de dados por padrão.
- Index responsivo e distinção desktop/web/PWA/híbrido; validação de links em GitHub Pages e de acesso móvel autorizado.
- Nenhum token, dado privado, cache ou temporário de desenvolvimento no pacote publicado.

### Testes de compatibilidade

- Windows.
- Linux.
- macOS.
- Arquiteturas suportadas.
- Diferentes resoluções.
- Diferentes navegadores.
- Android e iOS, quando aplicável.
- Ambientes com e sem aceleração por GPU, quando aplicável.

### Testes de interface

- Responsividade.
- Alinhamento.
- Sobreposição.
- Legibilidade.
- Menus.
- Ícones.
- Tooltips.
- Traduções.
- Navegação.
- Orientação vertical e horizontal.
- Tela cheia.

### Testes de desempenho e estabilidade

- Consumo de memória.
- Consumo de CPU.
- Consumo de GPU, quando aplicável.
- Tempo de inicialização.
- Sobrecarga.
- Utilização prolongada.
- Operações simultâneas.
- Arquivos grandes.
- Entradas inesperadas.
- Falhas de conexão.
- Falhas de armazenamento.
- Recuperação de erros.

### Testes de segurança e integridade

- Validação das entradas.
- Proteção dos dados.
- Permissões de arquivos.
- Dependências vulneráveis.
- Proteção de credenciais.
- Integridade dos instaladores.
- Integridade dos arquivos baixados.
- Segurança das atualizações.
- Prevenção de perda de dados.

### Testes de regressão

Todas as funcionalidades anteriormente aprovadas deverão ser novamente verificadas após alterações relevantes.

Uma melhoria não poderá comprometer algo que já funcionava corretamente.

## 19. Bancada de testes adversariais

Sempre que tecnicamente possível, utilize uma bancada automatizada de testes adversariais, dividida por especialidades.

As áreas de investigação deverão incluir:

- Lógica.
- Arquitetura.
- Interface.
- Instalação.
- Atualização.
- Desempenho.
- Segurança.
- Compatibilidade.
- Salvamento.
- Recuperação.
- Dependências.
- Usabilidade.
- Documentação.
- Tutoriais.
- Traduções.
- Regressões.

O processo deverá seguir o seguinte ciclo:

1. Executar os testes.
2. Identificar falhas e vulnerabilidades.
3. Investigar a causa.
4. Implementar a correção.
5. Revisar os componentes afetados.
6. Executar novamente os testes.
7. Verificar possíveis regressões.
8. Registrar as evidências.
9. Repetir o processo conforme necessário.

Não invente números de testes, agentes, ciclos ou resultados.

Diferencie claramente testes automatizados, testes sintéticos, simulações, avaliações por inteligência artificial e testes realizados em ambientes reais.

A quantidade de ciclos não substitui a qualidade e a cobertura dos testes.

## 20. Automação de compilação e publicação

Sempre que possível, implemente um sistema de integração e entrega contínua utilizando GitHub Actions ou ferramentas equivalentes.

O sistema deverá ser capaz de:

- Validar o código.
- Executar testes.
- Compilar os programas.
- Gerar executáveis.
- Gerar instaladores.
- Testar os pacotes gerados.
- Verificar a integridade dos arquivos.
- Gerar registros de compilação.
- Produzir relatórios.
- Organizar os arquivos para distribuição.
- Publicar versões aprovadas.
- Atualizar os links de download.

Utilize ambientes específicos para cada sistema operacional.

Uma compilação bem-sucedida em Linux não comprova que o instalador funciona no Windows ou no macOS.

Quando aplicável, utilize assinaturas digitais, mecanismos de verificação de integridade e procedimentos adequados de distribuição para cada plataforma.

### 20.1. Portão de estrutura, instalação e distribuição

O pipeline deve validar o manifesto, árvore, caminhos e links; gerar o artefato nativo único; conferir identidade, versão, arquitetura, hash e licenças; instalar em ambiente limpo; executar e atualizar a versão anterior; simular falha e recuperação; testar desinstalação; verificar o artefato disponível e atualizar o index. Quando o binário não puder ficar no Git, o Release e os links da raiz são validados como parte da distribuição.

Relatório de aprovação deve vincular commit, tag, artefato, tamanho, hash, SO/arquitetura, comandos, logs, testes, versão anterior e versão de destino. Uma CI verde de testes unitários, sem instalação real no sistema de destino, não aprova esse portão. Exceções devem ser declaradas em vez de ocultar resultados ausentes.

## 21. Relatório obrigatório de homologação

Cada entrega deverá possuir um relatório consolidado contendo:

- Nome do projeto.
- Versão entregue.
- Data da homologação.
- Alterações realizadas.
- Funcionalidades verificadas.
- Sistemas operacionais testados.
- Arquiteturas testadas.
- Ambientes utilizados.
- Quantidade real de testes executados.
- Testes aprovados.
- Testes reprovados.
- Correções realizadas.
- Evidências disponíveis.
- Logs relevantes.
- Resultado final.

Classifique cada requisito utilizando um dos seguintes estados:

- APROVADO.
- REPROVADO.
- NÃO TESTADO.
- NÃO APLICÁVEL — com justificativa.

Não classifique como aprovado aquilo que não foi efetivamente testado.

## 22. Critérios obrigatórios para aprovação final

O programa somente poderá ser considerado finalizado e homologado quando todos os requisitos obrigatórios aplicáveis estiverem aprovados.

Antes da entrega, confirme:

- [ ] Código-fonte completo e organizado.
- [ ] Funcionalidades implementadas.
- [ ] Funcionalidades anteriores preservadas.
- [ ] Interface revisada.
- [ ] Identidade visual completa.
- [ ] Ícones funcionando.
- [ ] Página INDEX funcionando.
- [ ] Links de download válidos.
- [ ] Instalador Windows compilado e testado.
- [ ] Instalador Linux compilado e testado.
- [ ] Instalador macOS compilado e testado.
- [ ] Execução direta funcionando, quando aplicável.
- [ ] Dependências corretamente distribuídas.
- [ ] Instalação limpa testada.
- [ ] Atualização testada.
- [ ] Preservação de dados testada.
- [ ] Recuperação de falhas testada.
- [ ] Desinstalação testada.
- [ ] Suporte ao português.
- [ ] Suporte ao inglês.
- [ ] Tutoriais internos funcionando.
- [ ] Sistema de ajuda funcionando.
- [ ] Tooltips disponíveis.
- [ ] Responsividade validada, quando aplicável.
- [ ] Documentação consolidada.
- [ ] Capturas reais das telas.
- [ ] README atualizado.
- [ ] Créditos de autoria.
- [ ] Testes funcionais concluídos.
- [ ] Testes de regressão concluídos.
- [ ] Testes de segurança concluídos.
- [ ] Testes de desempenho concluídos.
- [ ] Relatório de homologação disponível.
- [ ] GitHub atualizado.
- [ ] Arquivos de distribuição disponíveis.
- [ ] Ausência de falhas conhecidas impeditivas.

**Checklist complementar da revisão de 15/12/2026:**

- [ ] Modalidade desktop/web/móvel/híbrida (ou acervo/motor) declarada; exceções justificadas.
- [ ] Index da raiz corresponde à modalidade e aponta ao instalador real ou acesso operacional correto.
- [ ] Instalador único por plataforma/arquitetura aprovado; Windows com EXE de entrada na raiz da entrega.
- [ ] Presença física do instalador na raiz do repositório quando viável; exceção por tamanho/política com Release real e link direto verificado.
- [ ] Pastas e manifesto coerentes, sem lançadores concorrentes, dependências de desenvolvimento exigidas ou duplicação de versões ativas.
- [ ] Identificação automática de instalação existente; atualização no mesmo produto/caminho e preservação do AppId.
- [ ] Mesmo instalador lida com versão igual, superior, incompleta e incompatível.
- [ ] Backup, rollback, cancelamento e recuperação verificados.
- [ ] Dados separados dos binários e preservados, inclusive projetos e credenciais.
- [ ] Versão, arquitetura, tamanho, integridade, compatibilidade e links confirmados após publicação.
- [ ] Revisão de segurança e privacidade da distribuição, e evidência nativa por plataforma.

Caso exista uma reprovação ou algum requisito obrigatório ainda não testado, a versão não deverá ser apresentada como entrega final homologada.

## 23. Proibições expressas

Não será aceito:

- Entregar instaladores que não funcionam.
- Entregar scripts de compilação no lugar de instaladores.
- Exigir ferramentas de desenvolvimento do usuário final.
- Disponibilizar links inexistentes.
- Entregar páginas de download sem arquivos.
- Apresentar funcionalidades fictícias.
- Criar botões sem funcionamento.
- Remover funcionalidades anteriormente aprovadas.
- Simplificar mecanismos já desenvolvidos sem justificativa.
- Entregar interfaces desconfiguradas.
- Entregar documentação desatualizada.
- Inventar resultados de testes.
- Informar que um sistema foi testado sem evidências.
- Informar que um arquivo foi publicado sem verificar sua disponibilidade.
- Considerar uma compilação bem-sucedida como homologação completa.
- Considerar testes sintéticos como comprovação de funcionamento em sistemas operacionais reais.
- Transferir ao usuário a responsabilidade por resolver erros básicos de empacotamento.
- Entregar uma versão incompleta como se fosse definitiva.

Também fica proibido:

- Criar um Atualizar.exe obrigatório separado do instalador principal.
- Obrigar o usuário a desinstalar a versão anterior ou copiar arquivos manualmente para atualizar.
- Apagar dados, configurações, chaves, histórico ou projetos durante atualização ou reorganização.
- Usar o index de vitrine como falsa aplicação local, bloquear a versão web/móvel aprovada ou oferecer arquivo Windows como aplicativo móvel.
- Duplicar o projeto inteiro a cada versão, manter executáveis concorrentes na raiz ou apresentar arquivo fictício como instalador.
- Mover pastas sem validar dependências, caminhos, links, dados e regressões.

## 24. Tratamento de erros apresentados pelo usuário

Sempre que eu apresentar uma mensagem de erro, log, imagem ou falha de funcionamento:

1. Analise integralmente as informações apresentadas.
2. Identifique a causa real do problema.
3. Investigue os componentes relacionados.
4. Corrija a origem do erro, e não apenas sua consequência.
5. Verifique se o mesmo problema pode ocorrer em outras partes do programa.
6. Aplique correções preventivas quando necessário.
7. Execute novamente os testes.
8. Verifique se a correção provocou regressões.
9. Atualize a documentação.
10. Gere novamente os arquivos de distribuição necessários.
11. Atualize o GitHub, quando autorizado e tecnicamente disponível.
12. Apresente evidências da correção.

Não apresente soluções superficiais que apenas transfiram o problema para o usuário.

## 25. Regra final de entrega

O objetivo não é simplesmente desenvolver um código que teoricamente funcione.

O objetivo é entregar um produto completo, profissional, acessível, didático, organizado, distribuível e efetivamente utilizável.

Qualquer pessoa deverá conseguir acessar a página do projeto, identificar sua finalidade, baixar o programa, instalar, executar e aprender a utilizá-lo sem precisar possuir conhecimentos de programação.

Não quero entregas prematuras acompanhadas de uma lista de requisitos obrigatórios pendentes.

Continue o desenvolvimento, as correções e a homologação até resolver todos os problemas que estiverem ao alcance dos ambientes disponíveis.

Caso exista uma limitação técnica que impeça uma validação real, informe exatamente qual é a limitação, quais verificações foram realizadas e quais ainda são necessárias. Não declare aprovação sem evidências.

O padrão de qualidade deverá ser mantido em todos os meus projetos, independentemente de seu tamanho, tecnologia ou finalidade.

**Este protocolo é obrigatório e deverá orientar todas as etapas de desenvolvimento, atualização, revisão, homologação, documentação, distribuição e publicação dos meus programas.**

---

## Anexo A — Protocolo de engenharia e continuidade (consolidação anterior preservada)

**Idealização e direção: Douglas Corrêa Cavasso. Consolidação de 14/12/2026.**

Aplicável a projetos existentes e futuros, inclusive ao Triângulo. Base: adendo de 08/12/2026, seção CONTINUIDADE, e Revisão 4 (instalação e código) do documento mestre. É uma norma de trabalho e critérios de aceitação, não uma declaração de que todos os programas já os cumprem. Fichas específicas e pesquisas permanecem no documento mestre.

### A.0. Regra Zero — o documento não é o estado real do software

- O pedido explícito mais recente do autor, decisões autorizadas e contratos vigentes orientam a intenção. Código identificado por hash, execução, testes reproduzidos e feedback datado sustentam a evidência. Descrições antigas, mockups e relatórios são históricos, não autorização para reconstruir.
- Antes de alterar: localizar repositório e versão ativos; ler AGENTS.md quando existente; verificar mudanças não salvas, fila, travas, funções, telas, dados, integrações, testes e histórico. Registrar divergências.
- Classificar requisitos em confirmado em execução, presente sem teste, parcial demonstrado, ausente demonstrado, solução equivalente, conflito ou não verificado. Ausência documental não prova ausência no código.
- Programa finalizado recebe manutenção incremental. Preservar comportamento, interfaces, dados, desempenho, formatos e funções aprovados. Não substituir motores ou instalar dependências sem necessidade.
- Não tocar no cérebro canônico, mover pastas, sobrescrever trabalho, publicar ou aplicar mudanças reais sem a autorização exigida. Experimentar em cópias isoladas. Não compartilhar segredos, dados privados ou grafos automaticamente.
- Sem acesso ao código ou ambiente: marcar NÃO VERIFICADO. Não inventar testes, números, funcionalidades, capturas, agentes ou resultados.

### A.1. Fundação universal: contratos e decomposição

Identidade estável: id, nome, objetivo, não objetivos, plataforma, versão observada, caminho ativo, entradas/saídas e esquemas, dependências, permissões, restrições, requisitos aprovados, critérios de conclusão e fonte datada. Separar requisito, proposta e implementação observada.

Hierarquia: **programa → módulo → motor → ferramenta → ação → micro-operação**. Vincular cada item a arquivos, dependências, testes e requisitos; não reutilizar identificadores para funções distintas.

Ficha mínima de micro-operação: ID, versão, gatilho, pré-condições, entrada (tipo, unidade, limites), passos determinísticos, saída, efeitos colaterais, invariantes, falhas, diagnóstico, tratamento, rollback, testes positivo/negativo/de limite, evidência e evento de grafo.

Receita = sequência de micro-operações com parâmetros, dependências e validação. Fórmula = expressão, variáveis, unidades, domínio, hipótese, tolerância, exemplo, caso extremo, referência e teste. Não inventar coeficientes ou precisão.

Ordenar tarefas pelo grafo de dependências; ciclos precisam de condição de parada. Cada tarefa tem entrada, entrega mínima, teste de aceitação e plano de reversão.

### A.2. Motores compartilhados e transferência

Inventariar antes de criar bibliotecas: _COMUM, CELULAR, VOZ_PRONTA, TOUR_GUIADO, NERAEL_GEP e motores de geometria, física, visão e mídia. Confirmar APIs, versões, licenças e contratos. Preferir adaptadores a migrações invasivas; programas permanecem independentes.

Contratos por domínio:
- Geometria: coordenadas, unidades, transformações, malha, topologia, tolerâncias.
- Física: passo temporal, massa, rigidez, colisões, limites, estabilidade.
- Visão: imagem de origem, escala, regiões, confiança, correspondências e ambiguidades.
- Áudio: amostragem, canais, duração, direitos e proveniência.
- Padrões: partição treino/teste, hipótese, métrica, linha de base, incerteza e ausência de vazamento.
- Interface: tour, feedback, persistência, acessibilidade, perfil móvel e identidade de cada produto.

Mensagem mínima de integração: schema_version, event_id, producer_id, producer_version, timestamp, correlation_id, input_ref, payload, provenance, status, error_code. Rejeitar versões incompatíveis; idempotência quando possível; registrar timeout, cancelamento e erros sem dados sensíveis.

Transferência: origem → capacidade → contrato → adaptação → teste independente no destino → promoção autorizada. O sucesso num programa não comprova o mesmo no destino.

### A.3. Pesquisa de implementação, mimetismo e engenharia reversa

Pesquisar apenas lacunas demonstradas. Registrar URL, data, licença, versão, trecho pertinente, aplicabilidade, alternativa e teste. Pesquisa é proposta até aprovação.

Receita de reconstrução:
1. Delimitar referência e autorização.
2. Capturar entradas, estados e saídas observáveis.
3. Decompor geometria, aparência, movimento e interação.
4. Inferir hipóteses com confiança e alternativas.
5. Construir modelo mínimo independente.
6. Comparar sob entradas idênticas.
7. Testar casos novos.
8. Gerar 5–10 variações válidas quando aplicável.
9. Registrar diferenças e limites.
10. Promover somente após aprovação.

Modos: clone por imagem, réplica comportamental e criação do zero, respeitando licenças e permissões. Não contornar controles de acesso. Se a referência não determina profundidade ou mecanismo, marcar hipótese.

Perspectivas pertinentes: visual, geométrica, matemática, física, temporal, funcional, lógica, comportamental, relacional, estrutural, estatística e cognitiva.

Por lacuna: pergunta → fonte existente → algoritmo candidato → fórmula/pseudocódigo → protótipo isolado → teste oculto → comparação com versão ativa → proposta de integração.

### A.4. Especificação individual e interfaces

Ler seções cumulativas e registros posteriores, mas reconstruir inventário pelo software ativo. Vincular cada requisito ao teste correspondente. Não impor tecnologia nova por padrão.

Ficha de tela: ID, rota, função, elementos, estados vazio/carregamento/erro/sucesso, ação de cada controle, permissões, foco, atalhos, toque, cancelamento, desfazer/refazer, persistência e teste de navegação. Distinguir mockup de captura real.

Testar mouse, teclado, toque, pinça e orientação quando aplicáveis. Evitar sobreposição, rolagem presa, perda de foco e alvos pequenos. Medir desempenho, memória e FPS no dispositivo definido; não declarar metas atingidas sem medir.

Acesso móvel local, quando previsto: PIN aleatório por sessão, expiração, limitação de tentativas, proteção de dados e rotas administrativas. Vitrine pública, PWA e aplicativo local são perfis distintos. Preservar exceções aprovadas.

### A.5. Bancadas, maturidade e melhoria incremental

Executar testes adequados ao requisito: unitários, propriedades, integração, ponta a ponta, limites, adversariais em ambiente autorizado e isolado, inéditos, regressão, desempenho e uso real. Preservar testes aprovados. Registrar sementes e casos únicos; não confundir número de ciclos com qualidade da cobertura. Separar treino de prova oculta.

Maturidade por funcionalidade: M0 ideia; M1 pesquisa; M2 especificação; M3 protótipo; M4 implementação; M5 testes básicos; M6 testes complexos; M7 integração; M8 uso real; M9 aprendizado validado quando aplicável; M10 superioridade demonstrada contra referência definida. Evidência desconhecida não equivale a rebaixamento.

Gate: baseline → teste que demonstra falha/oportunidade → alteração mínima em cópia → repetir baseline e teste novo → comparar métricas → revisar efeitos colaterais → aprovar ou reverter. Sem regressão crítica, contratos obrigatórios aprovados, ganho demonstrado; tolerâncias definidas antes de testar.

Registro: experiment_id, versão antes/depois, hipótese, dados, seed, ambiente, comando, esperado/observado, tempo, falhas, logs, evidências e decisão. Guardar também fracassos. Diferenciar teste simulado, teste de código, navegador, sistema nativo e hardware.

### A.6. Documentação processável por IA

O Word é mestre de intenção, pesquisa e histórico; código ativo é evidência de implementação. Derivados são índices versionados, não fontes independentes de verdade. Gerar somente após inspeção e quando pertinente.

- AGENTS.md: regras, autorização e ordem de leitura.
- OBJETIVOS.md: identidade e requisitos com origem.
- ARQUITETURA.json, FUNCIONALIDADES.json, DEPENDENCIAS.json: módulos, contratos e relações.
- MICRO_OPERACOES.jsonl, FORMULAS.json, RECEITAS.json: operações, parâmetros e validação.
- TELAS.json, PESQUISA.md: ações, estados, fontes e hipóteses.
- TESTES.json, CONTRATO.py: casos e propriedades, sem substituir contratos vigentes.
- ESTADO_ATUAL.json, PROXIMA_TAREFA.json, HISTORICO.md: evidência datada, próxima ação, decisões e falhas.

Campos desconhecidos ficam nulos. Derivados registram source_ref, source_revision, code_revision, generated_at, schema_version e checksum. Resolver divergências antes de executar.

Contexto progressivo: L0 identidade; L1 estado/objetivo; L2 tarefa; L3 motor/dependências; L4 operações/receitas; L5 pesquisa; L6 histórico sob demanda. Carregar somente o necessário, incluindo restrições obrigatórias.

### A.7. Triângulo, grafo e passagem de trabalho

SUPERVISOR reconcilia estado, tarefa autorizada, recursos, travas e checkpoint. VIGIA reproduz falhas e testa contratos em cópias. FORJA propõe alteração mínima e usa receitas conhecidas antes de modelos permitidos. Laboratório e Qualificador validam de forma independente; o autor da mudança não deve aprová-la sozinho.

Fila: id, programa, versão-base, requisito, escopo, prioridade, dependências, orçamento, timeout, estado, checkpoint, contrato, rollback e autorização. Estados: descoberta → triagem → proposta → bancada → avaliação → aguardando aprovação → aplicação autorizada → verificação → concluída/revertida. Não reabrir sem pedido ou evidência de regressão.

Grafo: nós de domínio, ações, receitas, hipóteses, evidências e falhas; arestas tipadas com peso, origem, versão e confiança. Distinguir dados sintéticos, observações, hipóteses, experiência e conhecimento confirmado. Aprendizado de infraestrutura externa não é aprendizado interno do Nerael. Não escrever no cérebro canônico sem contrato e autorização.

Ordem: receita comprovada → composição → busca no grafo → hipótese/simulação → professor externo permitido → validação independente → registro. Preservar histórico e impedir vazamento de provas ocultas.

Passagem entre IAs: versão/hash, estado antes/depois, arquivos/diffs, comandos, resultados, limitações, decisões protegidas, próxima tarefa, retomada, rollback e experiência. Retomar checkpoint válido e revalidar dependências, sem repetir etapas concluídas.

### A.8. Padrão universal de instalação e atualização (Revisão 4)

Aplicar aos produtos desktop que precisem de instalação; preservar exceções de web/PWA, bibliotecas, forks, acervos e protótipos. Kit parametrizado com identidade própria, sem substituir um instalador existente que cumpra o contrato. Windows primeiro; Linux e macOS com builds e testes nativos.

Assistente gráfico personalizado: nome, logotipo, ícone, versão, autor, idioma, requisitos, espaço, licença, modo offline, navegação por teclado e DPI. Aplicativo em janela própria quando previsto. Não usar BAT como aplicativo final, nem abrir navegador por padrão.

| Detecção | Modo |
|---|---|
| Ausente | Instalar |
| Anterior | Atualizar |
| Igual | Reparar/desinstalar |
| Incompleta | Recuperar |
| Superior | Bloquear downgrade automático |

Detectar registro e manifesto, escopo, arquitetura, caminho e integridade; não executar binário encontrado apenas para descobrir versão. Comparar versões semanticamente, incluindo canal e pré-release. Se houver conflito, pedir escolha.

Destino, espaço, atalhos, componentes opcionais, dependências, permissões, rede e backup devem ser apresentados antes de aplicar. Exibir progresso medido por etapa; quando não mensurável, indicador indeterminado. Cancelamento seguro e logs consultáveis.

Manifesto: schema, product_id estável, version, commit, channel, os, arch, entrypoint, data_schema, min_data_schema, package_sha256, signature_ref, components, migration_plan, health_check. Preservar AppId existente. Hash e assinatura verificáveis em metadados externos. Dados e binários separados; segredos em cofre do sistema; preservar perfis, projetos, receitas, grafos e configurações.

Transação: obter trava → verificar pacote/assinatura/requisitos → pausa segura → backup verificável → preparar payload → migrar cópia → ativar → health check sem efeitos reais → registrar sucesso. Em falha, restaurar versão/dados, registrar diagnóstico e liberar trava. Diário persistente para recuperação de interrupções; não prometer atomicidade global. Desinstalação preserva dados por padrão.

Configurações > Atualizações: versão, canal, última verificação, disponibilidade, notas, tamanho, verificar, baixar e instalar mediante confirmação; pacote offline validado; pausa segura e reinício decidido pelo usuário. Sem execução arbitrária de scripts remotos.

Build: runtime escolhido conforme produto; versões fixadas, inventário/SBOM, licenças, binários por arquitetura em ambiente limpo, assinatura/notarização quando aplicável. Nunca desativar proteções do sistema. Windows: instalador assistido e launcher nativo; macOS: bundle .app e .pkg/.dmg; Linux: .deb/.rpm ou portátil identificado como tal.

Pipeline: lint/teste → build nativo → inventário/licenças → assinatura/hashes → instalação limpa/upgrade/rollback em VM → evidência → release. Separar nightly/beta/stable; não promover sem homologação. Página raiz: finalidade, sistemas, versão, notas, requisitos, download e checksum. Sugestão por SO com escolha manual. Vitrine não executa o backend local; jogos web aprovados permanecem acessíveis.

### A.9. Portão de conclusão e publicação

Antes de começar: qual versão está ativa? O que já funciona? Qual falha ou oportunidade foi demonstrada? Qual pedido autoriza? Qual alteração mínima resolve? Como provar ausência de regressão?

Antes de concluir: registrar versão efetivamente entregue, mudanças, testes reproduzíveis, falhas, limitações, evidência, próxima ação e rollback. Preservar resultados anteriores. Publicação exige autorização; confirmar commit/release depois da operação, não antes.

A documentação central fica em DOCUMENTA-O-BASE: um Word mestre cumulativo e este protocolo. Subdocumentos históricos já incorporados não precisam ser duplicados. Revisar privacidade, dados pessoais, credenciais e direitos das capturas antes de tornar o mestre público. Para arquivos grandes, utilizar Release ou Git LFS e confirmar hash e tamanho. Não alterar o código dos projetos para simplesmente atualizar a documentação.


## Registro da revisão

- 14/12/2026: consolidação de engenharia e continuidade, preservada no Anexo A e no histórico Git.
- 15/12/2026: incorporação do protocolo de 25 capítulos encaminhado pelo autor, com aprofundamento do padrão de pastas, index, instalador único, atualização no mesmo produto, exceções de modalidade e critérios de homologação. Os capítulos anteriores não foram excluídos; ajustes de redação somente para conciliar os fluxos de instalação e execução portátil.
