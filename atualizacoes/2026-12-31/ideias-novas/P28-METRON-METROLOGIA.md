# METRON (metrologia)

**Projeto independente — candidato de desenvolvimento (P28). Não instalado, não homologado como produto final.**

## Escopo funcional e arquitetura

Natureza: Programa/laboratório de metrologia e serviço de medição.

Design e fluxo: Cadastro de instrumento, leitura, calibração/documentos, tempo, faixa de validade, comparação e relatório de incerteza; estado sensor desconhecido/descalibrado.

Arquitetura de código e contratos: metron/{instrument_catalog,calibration_record,reading,units,uncertainty,time_sync,quality_flags}. Dados brutos, processamento e resultado separados.

Motores, reuso e integrações: ROBOFICINA, S3D, HEUREKA, CERBERUS, TÁTIL.

Etapas/dependências de execução futura: Contrato de leitura > instrumento simulado > comparação calibrada > export comum para consumidores.

Testes e critério de aceite: Sensor omitido/desconectado, timestamps, erro de unidade, incerteza, validade expirada; sem afirmar calibração sem certificado ou procedimento pertinente.

Vistas propostas: P28-T01 Registro de instrumentos  |  P28-T02 Leituras e comparação  |  P28-T03 Relatório de medição  |  Índice

## Evidência anterior e limites

Inventário R3 v6, 31/12/2026: R1 40 unitarios (24+16),13 UI,3 telas; 2 contextos FDM

Medidas declaradas e incerteza fixture; sem calibracao ou hardware real, TATIL pin R0.

Arquivo ZIP candidato original verificado por SHA256; seleção não destrutiva de texto..

## Publicação e dependências

Esta seleção preserva apenas fontes textuais próprias revisadas, testes e fixtures sintéticas identificadas. Exclui executáveis, imagens, dados privados, capturas, provas locais, backups e fornecedores com aprovação pública pendente. Não equivale ao pacote executável completo; executar apenas em ambiente de desenvolvimento auditado. Nenhuma nova suíte foi executada nesta triagem.

- Aferições fictícias e referências metodológicas; nenhum instrumento real nem certificado.


## Estado da publicação pública

Repositório previsto: METRON-METROLOGIA. Ainda não houve confirmação de criação remota. Fontes candidatas locais preservadas; nenhuma instalação afirmada.
