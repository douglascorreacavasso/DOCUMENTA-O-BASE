# Rodada 15 — Dados agregados e cronologia de versões

Pesquisa de referência, não execução de projeto. Dados de ensaio exclusivamente sintéticos; não importados em grafo vivo, nenhum treinamento, nenhum acesso a pessoas, biometria, câmera, contas, sistemas reais ou operação externa. Nenhum código, figura ou corpus de terceiros reproduzido. Hipóteses e testes não comprovados.

9 fontes primárias únicas nesta rodada.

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

### FRED release dates
Fonte: https://fred.stlouisfed.org/docs/api/fred/release_dates.html

- **Observação:** O calendário de divulgação não garante o instante em que a informação aparece em uma plataforma.
- **Limites:** Sem agendamento de transações; apenas educação.
- **Mapeamento e teste proposto:** Simular data divulgada e data disponível divergentes, manter timestamp de corte.
- **Hipótese não comprovada:** Separar relógios reduz falsa antecedência.
- **Programas:** ECONOMISTA, ARENA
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

### CVM DFP
Fonte: https://dados.cvm.gov.br/dataset/cia_aberta-doc-dfp

- **Observação:** Dados periódicos possuem revisões e versões; identificar apresentação, competência e unidade separadamente.
- **Limites:** Nenhuma empresa real, recomendação de investimento ou aconselhamento contábil.
- **Mapeamento e teste proposto:** Balanços sintéticos com republicação; não combinar períodos ou versões incompatíveis.
- **Hipótese não comprovada:** Manter proveniência permite explicar diferenças de revisão.
- **Programas:** ECONOMISTA, IMPOSTOS
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### CVM ITR
Fonte: https://dados.cvm.gov.br/dataset/cia_aberta-doc-itr

- **Observação:** Periodicidade intermediária e estrutura de contas devem ser explicitadas antes de relacionar relatórios.
- **Limites:** Sem análise de empresa real, ordens ou regras tributárias.
- **Mapeamento e teste proposto:** Relatórios sintéticos com ano completo e trimestre; identificar unidade e período divergentes.
- **Hipótese não comprovada:** A comparação com escopo equivalente reduz conclusões enganosas.
- **Programas:** ECONOMISTA, ARENA, IMPOSTOS
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### SPED ECD, manuais
Fonte: https://www.gov.br/sped/pt-br/assuntos/escrituracoes-digitais/ecd/manuais-e-documentos-tecnicos/

- **Observação:** Manuais e documentos técnicos ligados a versões demandam referência explícita antes de qualquer validação.
- **Limites:** Nenhuma regra fiscal inventada, declaração, cálculo tributário ou envio.
- **Mapeamento e teste proposto:** Registro pedagógico fictício com campo desconhecido e versão ausente; pedir revisão.
- **Hipótese não comprovada:** Rejeitar versão indefinida impede inferir regra não verificada.
- **Programas:** IMPOSTOS
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.
