<!-- PLANO-MELHORIAS-2026-12-21 -->
# PLANO DE MELHORIAS — 21/12/2026

Consolidação das 3 revisões (Kimi + ajustes do Doug + diagnóstico da Documentação 2026 part 1).
Regra geral: **menos fusão, menos "arquitetura universal", mais respeito ao que já está pronto.**
Cada repo citado recebeu um `STATUS.md` com status oficial + checklist fechado.

## Ordem de execução

1. **Proteção** — push/snapshot do que está só no PC (motores, TRAZ O MORTO, MRC 0.1.20) em branch/tag `snapshot-2026-12`; cópia versionada dos grafos; teste de restauração do backup do VA.
2. **Vitórias rápidas** — revisão fechada do TARÔ + apontamentos do jogo.
3. **Validação** — testes de extração/clone do ORFEU; fluxo principal da ROBOFICINA.
4. **Padronização mínima** — saída comum MRC/MRCF; 4 Fábricas evoluindo separadas.

## Status oficial por projeto

| Projeto | Repo | Status | Etapa |
|---|---|---|---|
| MRC | MRC | ATIVO | 1, 4 |
| MRCF (micropadrões) | MCRF---padr-es-de-dados-menores | ATIVO | 4 |
| Fábrica de Receitas | F-brica-de-Receitas | ATIVO | 4 |
| Fábrica de Regras | F-brica-de-Regras | ATIVO | 4 |
| Fábrica de Fórmulas | FABRICA_DE_FORMULAS | ATIVO | 4 |
| Fábrica de Metacognição | Fabrica_Metacognicao | ATIVO | 4 |
| ORFEU | ORFEU | ATIVO | 3 |
| ROBOFICINA | ROBOFICINA | ATIVO | 3 |
| TARÔ | TARO | ATIVO (revisão final) | 2 |
| XODÓ | XOD- | ATIVO (escopo congelado) | contínuo |
| XODÓ Studio | Studio-XODO | ATIVO | contínuo |
| Clique Divertido | Clique-Divertido | ATIVO (pacote) | independente |
| Super Trunfo Offline | SupertrunfoOffline | ATIVO (pacote) | independente |
| VA | VA---Vendedor-Assistente | ATIVO (proteção máxima) | 1 |
| NexSQL | NexSQL | ATIVO | — |
| PREGÃO | PREG-O | ATIVO | — |
| Bolsa de Valores | BOLSA-DE-VALORES | ATIVO | — |
| RIP | RIP---replica-imagem-programas | ATIVO | — |
| Artezão | ARTEZAO | ATIVO | — |
| MNEMOS | MNEMOS-Motor-de-Aprendizado-Cont-nuo | ATIVO | — |
| ESCRIBA | ESCRIBA | ATIVO | — |
| BIM | BIM---o-Jarvis | ATIVO | — |
| Arquiteto Infinity | -Arquiteto-Infinity | ATIVO | — |
| TRAZ O MORTO | TRAZ-O-MORTO-Recupera-o-Inteligente-de-Dados | ATIVO | 1 |
| Motores (ÍRIS, PRÁXIS, HEUREKA, MERE, CINÉTICA, MORFOGÊNESE, ONÍRIA, GÊNESIS) | 8 repos | ATIVO | 1 |
| HEM | HEM---HIPNOSE-E-MEDITACAO | ATIVO (manutenção) | baixa |
| Amor Explosivo | JOGO-Amor-explosivo | ATIVO | baixa |
| OTA | OTA | **ESTÁVEL / CONGELADO** | — |
| OCROTA | OCROTA | **ESTÁVEL / CONGELADO** | — |
| VOTRA | VOTRA-Vis-o-ptica-... | **ESTÁVEL / CONGELADO** | — |
| Baixar Vídeos | BAIXAR-VIDEOS | **ESTÁVEL / CONGELADO** | — |
| Grava Tela | GRAVA-TELA | **ESTÁVEL / CONGELADO** | — |
| SCAN3D ("Skull") | SCAN3D | **ACERVO** | — |

### Pendentes de identificação
- **RIP** e **Amor Explosivo** — repo existe no GitHub mas não há clone em Documents\GitHub; STATUS.md não aplicado.
- **"Rein"** — praticamente pronto; não achei repo com esse nome. Tratar como ESTÁVEL.
- **"Jogo / modificação com apontamentos"** — não ficou claro qual jogo é.

## Fusões canceladas
- MRC × MRCF: **não fundir** (generalista × especialista).
- OTA / OCROTA / VOTRA / SCAN3D em hub: **cancelado**.
- 4 Fábricas → Integrador: **adiado** (só depois de cada uma fechar o ciclo).
- Mantidas só: BIM = um só (desktop); MARKETING → Marketron.

## Governança da Documentação 2026 (part 1)
- [ ] Separar **Mestre Vivo** (sumário com versão ativa, hash/ZIP, data, aceite, bloqueios) de **Arquivo Morto** (logs, capturas antigas, pesquisas brutas).
- [ ] Tabela de IDs canônicos: `ID_CANONICO | Nome atual | Nomes antigos | Caminho/ZIP | Status` (resolve 31 × 33/39/44/66).
- [ ] Portão de aceitação por programa: *confirmado em execução* / *pendente-falha* / *próximo teste reproduzível*.
- [ ] Higienizar antes de publicar: caminhos `C:\Users\...`, `D:\`, `E:\`, travas manuais; **rotacionar a chave do Gemini** que já apareceu em chat.
- [ ] Matriz "proibido embutir": GPL/AGPL/SSPL e licenças `NÃO CONFERIDA` só como referência, nunca em binário público.
- [ ] Fechar a seção truncada do ORIGAMI (malhas, aceite do site das mãos, checklist de publicação).
- [ ] Orçamento de tempo/preempção em treinos pesados (evitar travas de 17h–60h como CIS e ORIGAMI).
- [ ] Corrigir nome `58 - TRAZ-DE-VOLTA.md` → TRAZ O MORTO.

<!-- EXECUCAO-2026-12-21 -->
## Execução 21/12/2026 (resumo)

- **Código alterado (com teste):** ORFEU (fim do `E:\` fixo → `ORFEU_TRABALHO_DIR`), XODÓ (`save_xodo.py` export/import versionado), VA (backup com teste de restauração + cópia fora via `VA_BACKUP_EXTRA`), MRCF (`saida_padrao.json` contrato `padroes-v1`).
- **Já estava pronto (só auditado):** TARÔ (integridade/sorteio testados), NexSQL (escrita bloqueada na conexão).
- **Não alterado por ter trabalho seu pendente:** MRC (28 arquivos), BIM (7), Metacognição (3).
- **Motores (varredura de 99 repos, todas as branches/tags/PRs):** HEUREKA e TRAZ O MORTO têm código em branch com PR #1 aberto (falta merge); PRÁXIS (`DOCUMENTA-O-BASE@dev/praxis-v06-source`), GÊNESIS (`DOCUMENTA-O-BASE@main/codigo-fonte`), MERE/DÉDALO (`DOCUMENTA-O-BASE@dev/dedalo-v060`) e ÍRIS (`OTA@dev/iris-v0.6.0`) estão em outro repo; **CINÉTICA, MORFOGÊNESE e ONÍRIA não têm código online**: no MOTRIZ estão só registrados ("pacote local"). Os outros motores (HEUREKA 1.0.0, ÍRIS 0.6.0, PRÁXIS 0.6.0, DÉDALO 0.6.0, GÊNESIS 0.7.0, TRAZ O MORTO, MNEMOS, CERBERUS) já têm código no repo MOTRIZ-Fabrica-de-Motores.
- **Achados sem mexer:** HEM com 631 WAV (~331 MB) no git; Artezão sem evento `acerto`; MNEMOS sem decisão/confiança/data; PREGÃO/Bolsa sem coletor no repo.
- **Varredura estática:** 20 repos ativos, 0 arquivos Python/JS quebrados.

## Execução 22/12/2026

- **Artezão:** eventos opcionais acerto/erro/padrao no grafo (testado; sem o campo nada muda).
- **4 Fábricas:** caso dourado com `versao_payload` em cada uma (Receitas 26 casos, Regras 4, Fórmulas 7, Metacognição 1).
- **HEM:** ferramenta `hem_wav_para_lfs.py` pronta (cuidado com a cota de 1 GB/mês do LFS).
- **Correções de auditoria:** MNEMOS já tinha decisão/origem/confiança/data (em inglês); o 'erro' do Artezão era log de exceção; Studio XODO não lê o save do bichinho.
