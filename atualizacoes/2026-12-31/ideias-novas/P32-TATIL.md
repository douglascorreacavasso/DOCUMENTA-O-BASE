# TÁTIL

**Projeto independente — candidato de desenvolvimento (P32). Não instalado, não homologado como produto final.**

## Escopo funcional e arquitetura

Natureza: Laboratório de sensores e reprodução de estados físicos, foco virtual/seguro.

Design e fluxo: Captura autorizada, mapa de sensores, medição e condições, reconstituição digital e comparação de propriedades observadas, relatório de fidelidade; controles de edição de dados derivados sem alterar originais.

Arquitetura de código e contratos: tatil/{sensor_adapters,raw_archive,physical_schema,state_model,reconstruction_sim,reference_compare,manifest}. Importar com unidades e erro, campos não medidos desconhecidos; motor candidato só gera simulação civil segura.

Motores, reuso e integrações: ROBOFICINA, PRÁXIS, CINÉTICA, PLAYER e METRON; MOTRIZ para candidato de reprodução.

Etapas/dependências de execução futura: Captura simulada > normalização e replay digital > comparar estado com referência > exportar modelo validado.

Testes e critério de aceite: Sensores heterogêneos, dados ausentes, taxa/tempo e conversão, tolerância por propriedade, desvio e fonte. Nenhuma promessa de reprodução total nem atuação perigosa.

Vistas propostas: P32-T01 Sensores e observação  |  P32-T02 Estado físico digital  |  P32-T03 Comparação de referência  |  Índice

## Evidência anterior e limites

Inventário R3 v6, 31/12/2026: R1 43 unitarios (21+22),13 UI,3 telas;393 frames, buffer pico20, flags0

Qualidade/replay virtual, sem fisica/captura/atuacao. Metron/Neuroscan ainda chamam R0.

Arquivo ZIP candidato original verificado por SHA256; seleção não destrutiva de texto..

## Publicação e dependências

Esta seleção preserva apenas fontes textuais próprias revisadas, testes e fixtures sintéticas identificadas. Exclui executáveis, imagens, dados privados, capturas, provas locais, backups e fornecedores com aprovação pública pendente. Não equivale ao pacote executável completo; executar apenas em ambiente de desenvolvimento auditado. Nenhuma nova suíte foi executada nesta triagem.


## Estado da publicação pública

Repositório previsto: TATIL. Ainda não houve confirmação de criação remota. Fontes candidatas locais preservadas; nenhuma instalação afirmada.
