# GARIMPEIRO — rodada 15

Pesquisa de referência, não execução de projeto. Dados de ensaio exclusivamente sintéticos; não importados em grafo vivo, nenhum treinamento, nenhum acesso a pessoas, biometria, câmera, contas, sistemas reais ou operação externa. Nenhum código, figura ou corpus de terceiros reproduzido. Hipóteses e testes não comprovados.

### FRED real-time periods
Fonte: https://fred.stlouisfed.org/docs/api/fred/realtime_period.html

- **Observação:** Data de referência e momento em que determinado valor estava disponível são dimensões diferentes.
- **Limites:** Sem conselho financeiro, projeção de retorno ou dados pessoais.
- **Mapeamento e teste proposto:** Série sintética com duas revisões; consulta as-of anterior não pode acessar revisão futura.
- **Hipótese não comprovada:** Vintage explícito evita vazamento temporal.
- **Programas:** GARIMPEIRO, ECONOMISTA, ARENA
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### FRED observations
Fonte: https://fred.stlouisfed.org/docs/api/fred/series_observations.html

- **Observação:** Parâmetros de unidade, frequência e agregação alteram a interpretação de uma série.
- **Limites:** Sem consulta de carteira ou comparação de ativos reais.
- **Mapeamento e teste proposto:** Misturar séries inventadas diárias e mensais e valores ausentes; bloquear agregação sem regra declarada.
- **Hipótese não comprovada:** Contratos de unidade reduzem comparações inválidas.
- **Programas:** GARIMPEIRO, ECONOMISTA
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### IBGE SIDRA
Fonte: https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/9481-novo-sidra-permite-consultar-facilmente-dados-de-estudos-e-pesquisas-do-ibge-tambem-em-dispositivos-moveis

- **Observação:** Dimensões de território, período e indicador devem ser preservadas junto da observação agregada.
- **Limites:** Não inferir indivíduos de grupos; nenhuma extração real.
- **Mapeamento e teste proposto:** Tabela inventada com diferentes níveis territoriais e unidades; impedir somas sobrepostas.
- **Hipótese não comprovada:** Preservar dimensões evita dupla contagem.
- **Programas:** GARIMPEIRO, ECONOMISTA
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### IBGE política de revisão (edição histórica)
Fonte: https://www.ibge.gov.br/biblioteca/visualizacao/livros/liv98008.pdf

- **Observação:** A distinção entre revisão programada e correção posterior inspira separar versões publicadas.
- **Limites:** Documento histórico, não política atual comprovada; sem replicar texto.
- **Mapeamento e teste proposto:** Dois tipos de revisão fictícia com motivo desconhecido; apresentar versões e não sobrescrever.
- **Hipótese não comprovada:** Rastreabilidade pode reduzir diferenças inexplicadas.
- **Programas:** GARIMPEIRO, ECONOMISTA
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### BCB comunicado 46468
Fonte: https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?numero=46468&tipo=Comunicado

- **Observação:** O anúncio de mudança da interface de séries é exemplo de dependência versionada.
- **Limites:** Não interpretar regras legais, calendário vigente ou operar serviços reais.
- **Mapeamento e teste proposto:** Fixture com adaptação de schema e unidade igual; falha fechada para campo inesperado.
- **Hipótese não comprovada:** Versionar adaptação ajuda a identificar regressão de ingestão.
- **Programas:** GARIMPEIRO
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.
