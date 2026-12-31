# DETETIVE — rodada 16

Pesquisa de referência, não execução de projeto. Dados de ensaio exclusivamente sintéticos; não importados em grafo vivo, nenhum treinamento, nenhum acesso a pessoas, biometria, câmera, contas, sistemas reais ou operação externa. Nenhum código, figura ou corpus de terceiros reproduzido. Hipóteses e testes não comprovados.

### RFC 9110, seção 9.2.2
Fonte: https://www.rfc-editor.org/rfc/rfc9110.html

- **Observação:** Semântica de método idempotente não torna toda ação repetível; dúvida sobre efeito exige reconciliação.
- **Limites:** Não repetir POST incerto nem operar serviços externos.
- **Mapeamento e teste proposto:** Simulador perde resposta de operação fictícia; consulta recibo antes de decidir repetir.
- **Hipótese não comprovada:** Consulta de recibo pode evitar duplicar efeitos.
- **Programas:** BIM, RIP, DETETIVE
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Playwright isolation
Fonte: https://playwright.dev/python/docs/browser-contexts

- **Observação:** Contextos de navegador separados controlam estado de teste e reduzem interferências entre casos.
- **Limites:** Não examinar sessões reais, cookies, histórico ou credenciais.
- **Mapeamento e teste proposto:** Interface sintética em dois contextos, comprovar estado independente e liberar recursos.
- **Hipótese não comprovada:** Isolamento reduz provas falsamente influenciadas por sessão anterior.
- **Programas:** RIP, DETETIVE, GESTOR-DE-ABAS
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Chrome Tabs API
Fonte: https://developer.chrome.com/docs/extensions/reference/api/tabs

- **Observação:** Operações e eventos de abas têm diferentes permissões e estados.
- **Limites:** Sem rastrear ou fechar abas reais; não pedir permissão ampla.
- **Mapeamento e teste proposto:** Máquina de estados fictícia com aba removida antes da atualização; manter trabalho e pedir revisão.
- **Hipótese não comprovada:** Identificador e estado separados evitam ações sobre aba obsoleta.
- **Programas:** GESTOR-DE-ABAS, DETETIVE
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### JSON Schema validation 2020-12
Fonte: https://json-schema.org/draft/2020-12/json-schema-validation

- **Observação:** O vocabulário descreve forma de documentos; schema válido não prova autorização ou efeito.
- **Limites:** Não ampliar acessos, não executar conteúdo de entrada.
- **Mapeamento e teste proposto:** Recibos sintéticos bem formados mas com autorização inválida; bloquear ambos os casos impróprios.
- **Hipótese não comprovada:** Gates independentes impedem confundir formato e permissão.
- **Programas:** BIM, RIP, FOTRIZ, DETETIVE
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.
