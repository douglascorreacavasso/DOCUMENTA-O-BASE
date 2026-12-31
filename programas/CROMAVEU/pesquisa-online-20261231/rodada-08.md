# CROMAVÉU — Rodada 08: UV, atlas, materiais, pintura e exportação 2D/3D

Reutilizar princípios de editor 2D e export de ativos próprios, preservando projeto autoral e estados de UI. Nenhuma tela ou paleta de outro aplicativo copiada.

Critérios planejados, não resultados de testes. A URL comum a mais de um projeto conta uma vez.

## 08-BBMODES — [Blockbench Overview & Tips](https://blockbench.net/wiki/guides/blockbench-overview-tips/)
- **Origem:** Blockbench; wiki oficial. **Acesso:** página oficial consultada. **Direitos:** licença documental não revista; não copiar telas, assets, plugin ou marca.
- **Observação documentada:** Ferramentas distinguem modo estrutural, pintura e animação; pivot, UV, texturas e canais temporais têm controles próprios, inclusive proteção de alpha.
- **Aplicação proposta:** Reforçar mesas existentes do PLAYER sem outro editor: sincronizar seleção por ID entre visão 3D e UV, travar alpha opcionalmente, fornecer timeline e backups.
- **Critério independente a executar:** Pintar uma face original e conferir somente texels mapeados; alteração de pivot preserva malha local; Undo retorna hash; mudar modo não muda projeto; teste de seleção 2D/3D.
- **ID:** `source:c7967c23b96ad19572e1bfdb` · conceito `concept:r08:bbmodes`.

## 08-SPRITE — [Sprite-sheet](https://aseprite.org/docs/sprite-sheet/)
- **Origem:** Aseprite; documentação oficial. **Acesso:** página oficial consultada. **Direitos:** direitos de documentação/software; consulta; não copiar programa/assets.
- **Observação documentada:** Importação de folhas usa offset, tamanho e folga; exportação seleciona camadas e quadros conforme tags. Atlas agrupa ativos para runtime.
- **Aplicação proposta:** Oficina 2D: preservar arquivo de autoria com layers e frames, gerar atlas + metadados de retângulo, pivot, duração, rotação/trim declarados.
- **Critério independente a executar:** Quatro quadros sintéticos em atlas irregular: importação reconstrói pixels e duração exatamente, tags selecionam só frames planejados; trim não altera pivot do sprite animado.
- **ID:** `source:5b53e79d8162aaa677b9908a` · conceito `concept:r08:sprite`.

## 08-ATLASCLI — [CLI — Aseprite](https://aseprite.org/docs/cli)
- **Origem:** Aseprite; referência oficial de opções. **Acesso:** página oficial consultada. **Direitos:** direitos do titular; documentação; não reproduzir comandos completos nem copiar código.
- **Observação documentada:** Pode exportar imagem empacotada e metadados; duplicação de pixels de borda por extrusão é opção distinta de margem; seleção de camadas altera saída.
- **Aplicação proposta:** Distinguir padding (espaço livre), extrusion (bordas replicadas), trim e packing determinístico; exportar um contrato de metadados próprio para PLAYER/FOTON.
- **Critério independente a executar:** Atlas sintético 4 cores sólidas: amostrar bilinear no limite e mips definidos, sem vazamento fora do limiar de cor pré-declarado; repetição do mesmo seed e inputs produz bytes iguais.
- **ID:** `source:17bc1fa15bf862ced6a4fc2e` · conceito `concept:r08:atlascli`.
