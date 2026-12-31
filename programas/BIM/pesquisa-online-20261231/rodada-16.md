# BIM — rodada 16

Pesquisa de referência, não execução de projeto. Dados de ensaio exclusivamente sintéticos; não importados em grafo vivo, nenhum treinamento, nenhum acesso a pessoas, biometria, câmera, contas, sistemas reais ou operação externa. Nenhum código, figura ou corpus de terceiros reproduzido. Hipóteses e testes não comprovados.

### Python queue
Fonte: https://docs.python.org/3.12/library/queue.html

- **Observação:** Limites de fila, reconhecimento de conclusão e contagem aproximada são mecanismos distintos.
- **Limites:** Sem alterar trabalhadores ou filas reais.
- **Mapeamento e teste proposto:** Fila sintética cheia, produção suspensa, itens concluídos e recusados com recibos.
- **Hipótese não comprovada:** Contrapressão reduz crescimento excessivo sem perder itens.
- **Programas:** BIM, RIP, FOTRIZ
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### SQLite Write-Ahead Logging
Fonte: https://www.sqlite.org/wal.html

- **Observação:** WAL permite concorrência em condições específicas e leitores prolongados podem atrasar checkpoints.
- **Limites:** Sem fazer checkpoint forçado ou copiar banco ativo; verificar versão e limitações.
- **Mapeamento e teste proposto:** Banco descartável, leitor longevo e escritor; medir backlog e não ocultar falha de checkpoint.
- **Hipótese não comprovada:** Separar backlog de tarefa e de WAL pode revelar gargalo.
- **Programas:** BIM, RIP, FOTRIZ
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### SQLite Online Backup API
Fonte: https://www.sqlite.org/backup.html

- **Observação:** A API de backup permite copiar incrementalmente banco por mecanismo da biblioteca.
- **Limites:** Não restaurar, alterar ou acessar banco real; fixture somente.
- **Mapeamento e teste proposto:** Backup de base artificial com escrita concorrente, integridade e sequência verificada.
- **Hipótese não comprovada:** Backup nativo pode melhorar reversibilidade sem copiar arquivo aberto.
- **Programas:** BIM, FOTRIZ
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### RFC 9110, seção 9.2.2
Fonte: https://www.rfc-editor.org/rfc/rfc9110.html

- **Observação:** Semântica de método idempotente não torna toda ação repetível; dúvida sobre efeito exige reconciliação.
- **Limites:** Não repetir POST incerto nem operar serviços externos.
- **Mapeamento e teste proposto:** Simulador perde resposta de operação fictícia; consulta recibo antes de decidir repetir.
- **Hipótese não comprovada:** Consulta de recibo pode evitar duplicar efeitos.
- **Programas:** BIM, RIP, DETETIVE
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### JSON Schema validation 2020-12
Fonte: https://json-schema.org/draft/2020-12/json-schema-validation

- **Observação:** O vocabulário descreve forma de documentos; schema válido não prova autorização ou efeito.
- **Limites:** Não ampliar acessos, não executar conteúdo de entrada.
- **Mapeamento e teste proposto:** Recibos sintéticos bem formados mas com autorização inválida; bloquear ambos os casos impróprios.
- **Hipótese não comprovada:** Gates independentes impedem confundir formato e permissão.
- **Programas:** BIM, RIP, FOTRIZ, DETETIVE
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Python concurrent.futures
Fonte: https://docs.python.org/3.12/library/concurrent.futures.html

- **Observação:** Futuros e executores distinguem tarefas iniciadas de canceláveis; dependências podem criar impasse.
- **Limites:** Sem terminar processos reais ou usar dados privados.
- **Mapeamento e teste proposto:** Tarefas artificiais com dependência e orçamento de workers; comparar fila limitada e bloqueio detectado.
- **Hipótese não comprovada:** Executar dependências sem espera circular pode reduzir travamentos.
- **Programas:** BIM, FOTRIZ, GESTOR-DE-ABAS
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.
