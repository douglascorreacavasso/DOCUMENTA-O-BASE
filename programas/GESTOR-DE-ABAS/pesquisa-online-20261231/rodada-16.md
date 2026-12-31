# GESTOR-DE-ABAS — rodada 16

Pesquisa de referência, não execução de projeto. Dados de ensaio exclusivamente sintéticos; não importados em grafo vivo, nenhum treinamento, nenhum acesso a pessoas, biometria, câmera, contas, sistemas reais ou operação externa. Nenhum código, figura ou corpus de terceiros reproduzido. Hipóteses e testes não comprovados.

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

### Python concurrent.futures
Fonte: https://docs.python.org/3.12/library/concurrent.futures.html

- **Observação:** Futuros e executores distinguem tarefas iniciadas de canceláveis; dependências podem criar impasse.
- **Limites:** Sem terminar processos reais ou usar dados privados.
- **Mapeamento e teste proposto:** Tarefas artificiais com dependência e orçamento de workers; comparar fila limitada e bloqueio detectado.
- **Hipótese não comprovada:** Executar dependências sem espera circular pode reduzir travamentos.
- **Programas:** BIM, FOTRIZ, GESTOR-DE-ABAS
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.
