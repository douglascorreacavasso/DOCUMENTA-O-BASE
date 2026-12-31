# ARENA — rodada 15

Pesquisa de referência, não execução de projeto. Dados de ensaio exclusivamente sintéticos; não importados em grafo vivo, nenhum treinamento, nenhum acesso a pessoas, biometria, câmera, contas, sistemas reais ou operação externa. Nenhum código, figura ou corpus de terceiros reproduzido. Hipóteses e testes não comprovados.

### FRED real-time periods
Fonte: https://fred.stlouisfed.org/docs/api/fred/realtime_period.html

- **Observação:** Data de referência e momento em que determinado valor estava disponível são dimensões diferentes.
- **Limites:** Sem conselho financeiro, projeção de retorno ou dados pessoais.
- **Mapeamento e teste proposto:** Série sintética com duas revisões; consulta as-of anterior não pode acessar revisão futura.
- **Hipótese não comprovada:** Vintage explícito evita vazamento temporal.
- **Programas:** GARIMPEIRO, ECONOMISTA, ARENA
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### FRED release dates
Fonte: https://fred.stlouisfed.org/docs/api/fred/release_dates.html

- **Observação:** O calendário de divulgação não garante o instante em que a informação aparece em uma plataforma.
- **Limites:** Sem agendamento de transações; apenas educação.
- **Mapeamento e teste proposto:** Simular data divulgada e data disponível divergentes, manter timestamp de corte.
- **Hipótese não comprovada:** Separar relógios reduz falsa antecedência.
- **Programas:** ECONOMISTA, ARENA
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### CVM ITR
Fonte: https://dados.cvm.gov.br/dataset/cia_aberta-doc-itr

- **Observação:** Periodicidade intermediária e estrutura de contas devem ser explicitadas antes de relacionar relatórios.
- **Limites:** Sem análise de empresa real, ordens ou regras tributárias.
- **Mapeamento e teste proposto:** Relatórios sintéticos com ano completo e trimestre; identificar unidade e período divergentes.
- **Hipótese não comprovada:** A comparação com escopo equivalente reduz conclusões enganosas.
- **Programas:** ECONOMISTA, ARENA, IMPOSTOS
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.
