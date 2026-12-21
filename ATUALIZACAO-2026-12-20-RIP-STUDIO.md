# ATUALIZAÇÃO — RIP Studio · 20/12/2026 (alpha.4)

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/43%20-%20RIP%20-%20R%C3%A9plica%20de%20Imagem%20de%20Programas/D43-I00%20-%20ICONE%20oficial%20-%20RIP%20-%20R%C3%A9plica%20de%20Imagem%20de%20Programas.png" width="56" align="left"> Ícone oficial: documento 2026 — recorte do logo image86.png.  
> Tela principal: [D43-I01 - TELA prototipo - tela_01_inicio - Início - Programas observa](imagens-dos-programas/43%20-%20RIP%20-%20R%C3%A9plica%20de%20Imagem%20de%20Programas/D43-I01%20-%20TELA%20prototipo%20-%20tela_01_inicio%20-%20In%C3%ADcio%20-%20Programas%20observados%20-%20Lista%20os%204%20programas.jpg)  
> Pasta de imagens: [43 - RIP - Réplica de Imagem de Programas](imagens-dos-programas/43%20-%20RIP%20-%20R%C3%A9plica%20de%20Imagem%20de%20Programas/LEIA-ME.md) · 17 imagens.


**Documento de referência:** "Documentação dos projetos 2026.docx" (mestre, 201 MB — seção "08 · RIP — Réplica de Programas (redesenho 16/11/2026)", 14 telas de protótipo em TELAS_V2, 1440×900). Fonte de verdade passou a ser o **git**; a cópia local do disco foi descartada pelo autor por estar desatualizada.

## Estado implementado (com prova de execução na máquina do autor, 20/12/2026)

1. **Tela Início conforme o protótipo (tela 01)**: título "Programas observados", os três cartões de passos (Gravar / Responder sim ou não / Gerar e testar), grade de programas com etiquetas de licença por cor (verde/amarela/vermelha) e linha de status por card; painel "Fila de trabalho" (um pesado por vez) e painel "O que o grafo já sabe" com **números reais do grafo local** (nós/arestas/eventos do rip-learning-graph), não dados fixos. Os quatro programas exibidos são os exemplos do protótipo, marcados como tais até haver observações reais.
2. **Barra de abas superior com os 13 nomes do desenho** + Clonador e GitHub; tema vidro azul-petróleo; rodapé de status.
3. **Clonador de código** (mimetismo): detecção de plataforma, rastreio de instalação, extração de identificadores de assemblies .NET e Modo Aula automático. Teste real na máquina do autor sobre `Downloads\Dungeon-Tycoon-SteamRIP.com\Dungeon Tycoon`: 847 arquivos, **Unity (Mono) 95%**, instalação rastreada pelo DungeonTycoon.exe, **6.414 identificadores + 1.791 textos** extraídos do Assembly-CSharp.dll.
4. **Aba GitHub**: conectar, listar, clonar, pull, status, commit+push, publicar em branch e criar repositório, via git do sistema, sem shell e sem guardar credenciais.
5. **Testes**: suíte completa **33/33 aprovada na máquina do autor** (Node v24.17.0), incluindo os novos módulos (24 + 23 casos).

## Registro de continuidade (PROTOCOLO §2)

- Nenhuma funcionalidade anterior foi removida; as rodadas alpha.1–alpha.3 (academia 56 cursos, grafo, editor Monaco, clonador, GitHub) permanecem.
- O que **não** está implementado do caderno nº 43 (e segue como próxima validação): gravação por janela do Windows com correlação clique→efeito (motor OTA→CIS), perguntas com trecho de vídeo, réplica HTML com tabela de regras e teste cego automatizado. O app marca esses caminhos na interface sem fingir execução.
- Publicação: via aba GitHub do próprio aplicativo (commit + push) ou git do sistema; branch `rodada-clonador-github`, sem auto-merge (PTSA §publicacao).
