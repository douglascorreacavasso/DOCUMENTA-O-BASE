# 54 — Arquiteto Infinity · documentação técnica individual

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/54%20-%20Arquiteto%20Infinity/D54-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20Arquiteto%20Infinity.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [54 - Arquiteto Infinity](imagens-dos-programas/54%20-%20Arquiteto%20Infinity/LEIA-ME.md) · 0 imagens.

**Idealização:** Douglas Corrêa Cavasso | **Revisão:** 14/12/2026 | **Versão observada:** 0.15.0 MVP
[Repositório oficial](https://github.com/douglascorreacavasso/-Arquiteto-Infinity) · [Documento mestre do projeto](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/blob/main/docs/documento-mestre.md)

## 1. Objetivo
Orquestrador conversacional local de equipes de agentes especializados para projetos independentes. Coordena GPT, Gemini e Ollama, registra ciclos, pareceres, memória textual, custos operacionais em chamadas e pacotes de evidência. Não é Codex, não controla conversas originais do ChatGPT, não executa automaticamente código nem usa Plus como crédito de API.

## 2. Arquitetura
Python + SQLite para execução e armazenamento local; pywebview e identidade Infinity Glass para cockpit. Planejador, especialista e revisor são os três papéis básicos; até oito especialistas adicionais por projeto. As chamadas são sequenciais. Roteador escolhe modelos autorizados, preferências individuais, disponibilidade e orçamento; modelos GPT/Gemini exigem credenciais próprias e consentimento remoto por projeto. Ollama permanece opcional e separado. Sessões por agente, memória coletiva resumida e histórico auditável, sem promessa de aprendizado dos pesos de LLM. A configuração automática por palavras-chave usa perfis fixos.

## 3. Fluxograma operacional
```mermaid
flowchart TD
 A[Objetivo e projeto] --> B[Selecionar equipe e modelos]
 B --> C[Verificar autorização, disponibilidade e orçamento]
 C -- Bloqueio --> D[Registrar erro / pausar]
 C -- OK --> E[Planejador]
 E --> F[Especialistas em sequência]
 F --> G[Revisor]
 G -- Rejeitado --> H{Retentativa autorizada?}
 H -- Sim --> C
 H -- Não --> D
 G -- Aceito e não duplicado --> I[Registrar ciclo e memória aprovada]
 I --> J{Meta alcançada?}
 J -- Não --> C
 J -- Sim --> K[Relatório e pacote de evidências]
 I --> K
```

## 4. Operação e telas
| Tela / recurso | Operação |
|---|---|
| Projetos | Objetivo, meta de ciclos, equipe, referência GitHub (não dá acesso ao código), autorização remota |
| Motores de IA | Catálogo GPT/Gemini autenticado, detecção Ollama, teste explícito, seleção e fallback |
| Equipe | Agentes e preferências por modelo, instruções, orientações adicionais |
| Rede | Nós de modelos, cores determinísticas, posição salva, partículas após respostas registradas, não tokens em tempo real |
| Auditoria | Estado de cada chamada, erros, latência, seleção de texto, histórico por agente, exportação |
| Entrega | ZIP de ciclos aceitos, HTML imprimível e manifesto de integridade |

Pausar antes de trocar configurações que exigem pausa; iniciar com um ciclo e verificar resposta dos três agentes. A meta conta contribuições aceitas e não exatamente duplicadas, não qualidade absoluta. Retentativas opcionais (0–5) podem consumir novas chamadas. Teto de chamadas inclui falhas e interrupções, não corresponde a valor monetário. HTTP 429: cooldown de 60 s. Orientações novas entram na próxima tentativa ainda não iniciada. O pacote contém entrega.html, ciclos.jsonl e manifesto.json, verifica hashes e sequência, usa nome único e preserva anteriores. Resultado parcial não equivale a conclusão do projeto.

## 5. Instalação e dados
Windows 10/11 x64: instalador ArquitetoInfinity-Setup.exe, quando efetivamente publicado pelo workflow; não exige Python instalado, pode precisar WebView2. Dados ficam em %LOCALAPPDATA%/ArquitetoInfinity/. Fazer backup antes de atualizar. O EXE não é assinado conforme README; conferir origem e checksum. Chaves ficam em memória de sessão; não incluir em logs, pacotes ou GitHub. Nenhum acesso remoto é necessário se o projeto usar somente Ollama local.

## 6. Validação, histórico e limites
Versões 0.4–0.11 documentam retentativas, orçamento, pacote, seleção e detecção de modelos, otimização operacional por latência/taxa de resposta, configuração guiada, busca histórica, diagnóstico e rede interativa. Consultar [CHANGELOG](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/blob/main/CHANGELOG.md) para histórico integral e [arquitetura](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/blob/main/docs/arquitetura.md). Comando: python -m unittest discover -s tests -v. Os testes documentados utilizam provedores simulados. Não foram repetidos nesta revisão. Compilação Windows, APIs reais e homologação de entrega exigem verificação local.

Feedback recente: falha em rodada 9 e botões de relatório/pacote sem resposta em versão antiga. Não se declara resolvido sem reproduzir na versão atual. Casos de aceitação: simular erro de provedor em ciclo 9, exportar relatório com falhas, gerar ZIP parcial com ciclos aceitos, validar arquivos e destino e mostrar erro de escrita explicitamente. Não publicar conversas privadas.

**Capturas:** README distingue imagens de conceito de capturas reais. Capturas atuais pendentes: seleção de motores, projetos/equipe, rede, auditoria, erro e entrega com dados sintéticos. Não incorporar imagens conceituais como tela executada.

Fonte: README.md blob 8f55530825f8, consultado em 14/12/2026. Documento Markdown revisável; Word e homologação visual pendentes.


## Atualização — V0.24.0 (15/12/2026)
A versão observada no README é 0.24.0. Novas integrações de provedores: Claude, Groq, OpenRouter, Kilo Gateway, Requesty, Z.AI, NVIDIA NIM, SambaNova e Ollama Cloud, além de GPT, Gemini e Ollama local. O cofre local DPAPI e as preferências anteriores são preservados. A V0.23 mantém evidências de compatibilidade textual por servidor ou impressão digital de credencial/modelo, sem guardar chave ou prompt nessa tabela; cache positivo de sete dias, limite de 10 mil registros e exclusão de incompatibilidade explícita. Falhas temporárias não equivalem a incompatibilidade permanente.
Na V0.24, a edição de objetivo cria revisão identificável, com contagem de ciclos, chamadas e evidências por revisão; a resposta histórica permanece disponível. Relatório Markdown e ZIP incluem revisão, hash e modelos. Até três especialistas adicionais em paralelo quando há provedores elegíveis e autorização. As chamadas são textuais; não executam código externo nem controlam chats do ChatGPT. A documentação do instalador Windows x64 prevê WebView2 quando ausente, preservação de dados locais e verificação de origem e hash. Testes da V0.24 e build Windows estavam em andamento quando consultados; não afirmar nova homologação.
[Commit de referência](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/commit/1d36998525f4b3d1ec0288f4d32a524cbdb775d2) · [CI núcleo](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/actions/runs/49470055482) · [CI instalador](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/actions/runs/49470055427).

## Atualização observada — v0.25.0 (15/12/2026)
[Snapshot](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/commit/da6f050d64ebb99ab879dcc19be72963082008d4) · [README fixado](https://github.com/douglascorreacavasso/-Arquiteto-Infinity/blob/da6f050d64ebb99ab879dcc19be72963082008d4/README.md). MVP local textual, SQLite, provedores autorizados, pausa/retomada e exportação de evidências; o README descreve instalador Windows, preservação de dados e testes com provedores simulados. A versão 0.25 não implica homologação de integrações reais ou da distribuição. [Histórico recente](atualizacoes/2026-12-15/revisao-integral/54%20-%20-Arquiteto-Infinity.md).

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 4

1. Decidir: fundir com o BIM, virar casca do AutoContinuar ou seguir como orquestrador. Por quê: pedido direto: o objetivo original já foi atendido por outro programa
2. Usar o GPT em modo chat pela assinatura (sem API), como pedido. Por quê: hoje integra por API/chaves
3. Fila de tarefas por repositório com commit automático. Por quê: objetivo declarado
4. Memória do que cada IA acertou/errou em cada projeto (grafo). Por quê: escolher melhor o modelo
5. Tema claro. Por quê: só Glass escuro
6. Capturas de tela atualizadas no README. Por quê: quem chega ao repositório não vê o programa
7. Acessibilidade: navegação por teclado, contraste e tamanho de fonte ajustável. Por quê: amplia quem consegue usar e evita retrabalho depois

### Da análise da estrutura do código

1. **Alta.** Quebrar engine.py por responsabilidade: provedores, fila, permissões e memória. Por quê: É o ponto único de falha; só _answer tem 156 linhas.
2. **Média.** Manter uma só pasta local: no PC existem '-Arquiteto-Infinity' e '∞ Arquiteto Infinity', do mesmo repositório. Por quê: Editar numa e enviar pela outra gera conflito.
3. **Média.** Mostrar na tela os acertos e erros de cada IA que o grafo guarda. Por quê: O dado já é gravado e ajuda a confiar na escolha.
