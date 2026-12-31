# NEUROSCAN

**Projeto independente — candidato de desenvolvimento (P31). Não instalado, não homologado como produto final.**

## Escopo funcional e arquitetura

Natureza: Laboratório de leitura cerebral passiva; sem emissão.

Design e fluxo: Pesquisar conjunto EEG autorizado, conferir metadados, visualizar registros, anotar artefato/qualidade e comparar classificação; relatório com incerteza. Nenhuma intervenção cerebral.

Arquitetura de código e contratos: neuroscan/{import_public,signal_quality,artifact_labels,feature_store,classifier,evaluation,report}; processamento offline sem ligação a atuadores de estimulação.

Motores, reuso e integrações: MRC, SUTIL, HEUREKA, BIM e MIRAGEM apenas em leitura voluntária/passiva.

Etapas/dependências de execução futura: Bases públicas e simuladas > análise qualidade > classificação simples com validação > revisão por especialistas.

Testes e critério de aceite: Separar amostras treino/teste por pessoa, ruído, falso comando, falta de autorização e abstinência; sem diagnóstico, indução de alucinação ou parâmetros de estimulação.

Vistas propostas: P31-T01 Registro EEG passivo  |  P31-T02 Visualização e artefatos  |  P31-T03 Avaliação de classificação  |  Índice

## Evidência anterior e limites

Inventário R3 v6, 31/12/2026: R1 39 unitarios (20+19),11 UI,3 telas; 36 sinais+6 controles vazios, 0 falsos clear

Sinal matematico sintetico, sem biometria, diagnostico, treinamento, comando ou integracao TATIL R1.

Arquivo ZIP candidato original verificado por SHA256; seleção não destrutiva de texto..

## Publicação e dependências

Esta seleção preserva apenas fontes textuais próprias revisadas, testes e fixtures sintéticas identificadas. Exclui executáveis, imagens, dados privados, capturas, provas locais, backups e fornecedores com aprovação pública pendente. Não equivale ao pacote executável completo; executar apenas em ambiente de desenvolvimento auditado. Nenhuma nova suíte foi executada nesta triagem.

- Somente leitura passiva/sintética; sem diagnóstico, intervenção, estimulação ou atuação.


## Estado da publicação pública

Repositório previsto: NEUROSCAN. Ainda não houve confirmação de criação remota. Fontes candidatas locais preservadas; nenhuma instalação afirmada.
