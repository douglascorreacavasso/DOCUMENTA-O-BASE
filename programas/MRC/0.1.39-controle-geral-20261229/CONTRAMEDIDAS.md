# MRC — recuperação de evidências originais

A [PR #6](https://github.com/douglascorreacavasso/MRC/pull/6) acrescenta auditoria independente, somente leitura, com identificação do contrato da receita/etapa, arquivo ausente, hash divergente, estado não terminal, etapa bloqueada e versão incorreta. A substituição por uma receita alternativa não valida o contrato original. A interface oferece consulta e verificação automática uma vez ao término ou falha da fila.

O plano de recuperação preserva o original, prioriza recuperar evidência genuína e mantém insumos ou operadores não verificados como pendências. Nenhuma lacuna é preenchida artificialmente. O auditor pode ser executado localmente sem iniciar cálculo; sua integração nativa por API permanece candidata até recompilação e homologação do backend Windows.

Validado: 12 testes unitários, 2 testes de rota isolada e 52 verificações no Edge com API simulada. Código e documentação publicados; dados privados e lista de pendências permanecem locais.
