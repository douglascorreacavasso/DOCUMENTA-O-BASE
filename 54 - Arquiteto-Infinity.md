# 54 — Arquiteto Infinity · documentação técnica individual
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
