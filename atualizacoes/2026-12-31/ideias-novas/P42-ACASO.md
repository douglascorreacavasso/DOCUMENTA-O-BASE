# ACASO

**Projeto independente — candidato de desenvolvimento (P42). Não instalado, não homologado como produto final.**

## Escopo funcional e arquitetura

Natureza: Laboratório de resultados inesperados.

Design e fluxo: Experimento e baseline, achados secundários, reprodução e aplicação potencial, lista de falso achado e evidência. Separar objetivo principal e medição incidental.

Arquitetura de código e contratos: acaso/{experiment_reader,secondary_metric,anomaly_candidate,replication,claim_record,registry}; preservar métricas e condições, múltiplas comparações explícitas.

Motores, reuso e integrações: HEUREKA, MRC, SUTIL, CAIN, MNEMOS, JANUS.

Etapas/dependências de execução futura: Analisar testes sintéticos > detectar efeito secundário > replicar em holdout > registrar.

Testes e critério de aceite: Exemplo reduz recursos sem precisão, ruído, regressão de qualidade, diferença real reproduzida; não converter acaso em prova automática.

Vistas propostas: P42-T01 Experimentos e baseline  |  P42-T02 Achados inesperados  |  P42-T03 Registro e aplicação  |  Índice

## Evidência anterior e limites

Inventário R3 v6, 31/12/2026: 1.0.1 36 testes, rollback30, UI/export e launcher; recibo divergente rejeitado

Experimento sintetico pareado; sem aposta, previsao, intervencao ou dados reais.

Arquivo ZIP candidato original verificado por SHA256; seleção não destrutiva de texto..

## Publicação e dependências

Esta seleção preserva apenas fontes textuais próprias revisadas, testes e fixtures sintéticas identificadas. Exclui executáveis, imagens, dados privados, capturas, provas locais, backups e fornecedores com aprovação pública pendente. Não equivale ao pacote executável completo; executar apenas em ambiente de desenvolvimento auditado. Nenhuma nova suíte foi executada nesta triagem.

- Reuso interno de outros motores e/ou ativos não redistribuído: verificar direitos antes de compor publicação executável.


## Estado da publicação pública

Repositório previsto: ACASO. Ainda não houve confirmação de criação remota. Fontes candidatas locais preservadas; nenhuma instalação afirmada.
