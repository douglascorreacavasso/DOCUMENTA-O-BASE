# Padrão de janela nativa do portfólio

Definição aprovada por Douglas em 24/12/2026, 21h41 BRT. Aplica-se a todos os nossos executáveis Windows, inclusive Electron, WebView2 e outras tecnologias.

- O cabeçalho original do próprio aplicativo é a área de título: nenhuma segunda faixa, nenhum ícone ou nome duplicado e nenhum número de revisão visível nele.
- Identidade própria e ICO real no executável e na janela; manter o logotipo existente quando já aprovado.
- Sem moldura branca, com cantos superiores arredondados, cantos inferiores retos, sem cortar conteúdo, e maximização retangular sem espaços vazios.
- Minimizar/maximizar/restaurar/fechar integrados à área de vidro, acessíveis; arraste e redimensionamento usáveis. Provar em duas resoluções incluindo uma menor.
- Manter recursos, dados, funções e histórico; backup, candidata isolada, testes de regressão e captura real. Não declarar um novo instalador ou atualização de produção se só a candidata foi testada.
- Quando houver trabalho local, abrir o executável real e exibir progresso ligado ao trabalho efetivo; nunca mostrar animação como se estivesse processando quando não há trabalho.
- Começar CCS e CROMAVÉU, depois migrar demais programas registrados, um por vez; nenhuma substituição estética quando a estrutura e funcionalidade não forem preservadas.