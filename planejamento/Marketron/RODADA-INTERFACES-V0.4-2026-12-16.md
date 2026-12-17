# Rodada V0.4 — integração pela interface e validação visual de receitas
16/12/2026. Seis programas receberam alterações funcionais, sem alterar identidades visuais existentes nem exibir a rede.
| Programa | Commit | Entrega | Testes confirmados |
|---|---|---|---|
| Marketron | 254977f2189620dc426612924a1c53d38869f3fe | Central de especialistas na seção Integrações: importar 3 tipos de pacote, selecionar receita, preparar pedido, revisar variante e aprovar, baixar JSON, conferir relatório | 151 testes + autoteste; 49942321654 success |
| Pesquisador | debee74e65fdffd9f1a5a02ce7c4856873934ace | Importar arquivo e exportar ResearchPack em modo real; rejeitar saída desatualizada | 49942479058 success |
| Criador | e9d3a6bb0f4fb063fd1ae66807d66bb7b5a612cc | Importar pedido e exportar CreativePack pela janela | 49942566366 success |
| Publicador | 5d380ec1231b9d8aa25938cee802b5f7328c7ee8 | Fila visual, revisão antes de importar, consulta, cancelamento e exportação sem envio | 49942699718 success |
| Analista | 8cb89e9823761ca21197e9c4f859895975c361d9 | Importar observações e exportar AnalysisReport pela janela | 49942583130 success |
| FOTON | 52b42c78f0a5a3168db9544b80635249b7bb132f | Mesa de validação em três painéis; biblioteca com amostras separadas e classificação; PNG exclusivo | 49943071531 success |
## Circuito e regressão
Run 49940124402: Linux passou; Windows falhou ao imprimir a mensagem final com seta Unicode, depois das verificações. Correção de UTF-8 no stdout e ambiente. Run 49942321706: circuito local completo aprovado nos dois sistemas, com as versões V0.3 dos especialistas e central V0.4 do gerente. Validação dos seis pacotes SkillExperiencePack contra JSON Schema. Run 49943153369, com versões V0.4 fixadas no commit 3c2d4d6dcf5aa4639bcb5e05088136ca4542090d, ainda em execução na consulta inicial. Conferir resultado final no Actions.
## Limites e pendências
A troca é assistida por arquivo, não coordenação automática de executáveis. Pesquisador/Criador/Analista ainda aceitam entrada JSON textual, não formulários completos. Publicador não envia remotamente; FOTON oferece mesa de validação, não editor por camadas. O CI exercita núcleos, contratos e CLIs, não comprova aparência, funcionamento de todos os botões ou instalação limpa. A rede permanece adaptativa inicial; criação e promoção automática de novas receitas e assimilação Nerael pendentes. As 70 telas continuam especificação de aceite, não contagem de telas implementadas. Próximos itens: formulários estruturados, pesquisa externa autorizada, estúdios de mídia, CMP, gráficos e testes experimentais, camadas e filtros, coordenação automatizada, instaladores e homologação visual.
