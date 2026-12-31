# Complemento da rodada 18 — P16 — mimetismo funcional de editor de design, Canva/Canvas

Pesquisa adicional, não rodada nova; dados de teste exclusivamente fictícios. Nenhuma implementação, execução, conexão a serviços reais, cópia de interface protegida/código/assets, acesso a credenciais ou treinamento. Notas autorais e hipóteses propostas.

## Canva Design Editing API
Fonte primária: https://www.canva.dev/docs/apps/design-editing/
Origem: Canva Developers SDK, documentação pública do fornecedor; acesso: página oficial consultada 31/12/2026.
Direitos: consultar e sintetizar; não copiar marcas, modelos, interface, fontes, assets ou código do SDK.
Observação relatada: A API pública descreve documentos com páginas, coleções ordenadas de elementos e edição de grupos; sincronizações podem delimitar operações de desfazer. Há limites por tipo de projeto.
Aplicação proposta: Na mesa própria de design, representar página, elemento, grupo e pilha com IDs estáveis, histórico transacional e recursos autorizados. Não copiar templates/interface Canva.
Teste independente proposto (não executado): Fixture: mover dois elementos entre grupos, mudar ordem Z e desfazer/refazer uma transação; comparar estrutura e SHA do manifesto, inclusive após cancelar.

## WHATWG HTML — canvas
Fonte primária: https://html.spec.whatwg.org/multipage/canvas.html
Origem: HTML Living Standard, seção canvas, atualização 21/12/2026; acesso: página oficial consultada 31/12/2026.
Direitos: documentação normativa para síntese; licença e atribuição de código não presumidas; não copiar exemplos.
Observação relatada: O canvas oferece contextos distintos de renderização; o 2D separa estado de desenho, caminhos, transformações e serialização do bitmap. A saída visual não equivale a uma árvore semântica editável.
Aplicação proposta: Separar modelo vetorial/documento persistente da prévia raster. Exportar somente assets próprios e autorizados; manter descrição acessível e evitar perda em edições reversíveis.
Teste independente proposto (não executado): Gerar três formas geométricas próprias, exportar PNG e reabrir modelo; comparar formas/ordem preservadas, alfa e quadro vazio. Nenhuma leitura de imagem externa.

## CSS Transforms Module Level 1
Fonte primária: https://www.w3.org/TR/css-transforms-1/
Origem: W3C Candidate Recommendation, 14/02/2019; acesso: página oficial consultada 31/12/2026.
Direitos: W3C permissive document license indicada; notas autorais, sem código/trechos, reuso sujeito a termos.
Observação relatada: Transformações 2D relacionam coordenadas locais e ancestrais; a origem de transformação e ordenação de matrizes influem no resultado. Renderização e layout têm comportamentos distintos.
Aplicação proposta: Modelo próprio de seleção com transformação local/pai e pivot explícitos; evitar alterar objeto original durante prévia; declarar comportamento quando matriz não invertível.
Teste independente proposto (não executado): Oráculo analítico de pontos em três grupos artificiais: tradução/rotação/escala com pivot, inversão válidas e matriz singular rejeitada; desfazer restaura estado anterior.

## Pointer Events Level 4
Fonte primária: https://www.w3.org/TR/pointerevents/
Origem: W3C Working Draft 17/12/2026, não recomendação; usar versões suportadas após prova; acesso: página oficial consultada 31/12/2026.
Direitos: W3C permissive document license indicada; síntese, nenhum código ou identidade de dispositivo armazenada.
Observação relatada: Eventos permitem abstrair operações de mouse, toque e caneta; capture associa fluxo ao alvo até término/cancelamento. Não presumir disponibilidade de funções de draft.
Aplicação proposta: No editor próprio, máquina de estado de arrasto com selecionar, prévia, confirmar ou cancelar. Limitar interação à área de edição atual e não persistir identificadores de dispositivos.
Teste independente proposto (não executado): Fixture de eventos artificiais: entrar/sair da área, cancelar arrasto, múltipla seleção de objetos próprios e fechar a janela; nenhum deslocamento irreversível sem confirmação.
