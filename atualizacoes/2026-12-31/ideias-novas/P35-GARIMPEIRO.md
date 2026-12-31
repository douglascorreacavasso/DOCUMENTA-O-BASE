# GARIMPEIRO

**Projeto independente — candidato de desenvolvimento (P35). Não instalado, não homologado como produto final.**

## Escopo funcional e arquitetura

Natureza: Programa/motor de oportunidades comerciais.

Design e fluxo: Painel origem de dados autorizados, grupos de reclamações, necessidades, lacunas de produto e fichas de oportunidade com evidências; comparação de ocorrências e filtros de qualidade.

Arquitetura de código e contratos: garimpeiro/{source_catalog,ingest,normalize,cluster,opportunity_record,evidence_view}; dedup, trilha de procedência e anonimização.

Motores, reuso e integrações: MARKETRON, MERCÚRIO, MRC, PESQUISADOR; exporta oportunidade ao ALQUIMISTA.

Etapas/dependências de execução futura: Conjunto fictício de avaliações > agrupamento > ficha verificável > ponte ALQUIMISTA.

Testes e critério de aceite: Duplicata, opinião vs fato, amostra enviesada/pequena, confiança e fonte; nenhuma promessa de demanda ou vendas.

Vistas propostas: P35-T01 Dados e origens  |  P35-T02 Necessidades agrupadas  |  P35-T03 Ficha de oportunidade  |  Índice

## Evidência anterior e limites

Inventário R3 v6, 31/12/2026: 0.1.1 48 testes, rollback41; historico ALQUIMISTA 21 preservado, nao somar

Sem scraping, feedback real, dados pessoais ou integracao.

Arquivo ZIP candidato original verificado por SHA256; seleção não destrutiva de texto..

## Publicação e dependências

Esta seleção preserva apenas fontes textuais próprias revisadas, testes e fixtures sintéticas identificadas. Exclui executáveis, imagens, dados privados, capturas, provas locais, backups e fornecedores com aprovação pública pendente. Não equivale ao pacote executável completo; executar apenas em ambiente de desenvolvimento auditado. Nenhuma nova suíte foi executada nesta triagem.

- Reuso interno de outros motores e/ou ativos não redistribuído: verificar direitos antes de compor publicação executável.


## Estado da publicação pública

Repositório previsto: GARIMPEIRO. Ainda não houve confirmação de criação remota. Fontes candidatas locais preservadas; nenhuma instalação afirmada.
