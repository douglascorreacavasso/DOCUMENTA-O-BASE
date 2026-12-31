# Complemento da rodada 16 — A13 — MÃOS: interação autorizada em sandbox

Pesquisa adicional, não rodada nova; dados de teste exclusivamente fictícios. Nenhuma implementação, execução, conexão a serviços reais, cópia de interface protegida/código/assets, acesso a credenciais ou treinamento. Notas autorais e hipóteses propostas.

## Microsoft UI Automation Overview
Fonte primária: https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-uiautomationoverview
Origem: Microsoft Learn, Win32 accessibility framework; acesso: página oficial consultada 31/12/2026.
Direitos: consulta a documentação; termos de uso/código devem ser verificados; não copiar exemplos.
Observação relatada: O framework representa controles por objetos e separa fornecedor de informações da aplicação cliente. Suporte a operações pode variar com componentes e contexto; acesso não prova autorização.
Aplicação proposta: Contrato consultivo de uma aplicação sintética própria: alvo permitido, janela explícita, contexto e capacidade; ausência/escopo divergente resulta em abstenção. Não enumerar desktop ou outras aplicações.
Teste independente proposto (não executado): Fixture de duas janelas inventadas com botões iguais e alvo selecionado; rejeitar qualquer elemento fora da janela mock autorizada, acesso revogado ou capacidade ausente.

## Microsoft UI Automation Control Patterns Overview
Fonte primária: https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-controlpatternsoverview
Origem: Microsoft Learn, padrões de controles (URL final após redirecionamento); acesso: página oficial consultada 31/12/2026.
Direitos: consulta e síntese; sem cópia de SDK/código.
Observação relatada: Tipos de controle podem expor padrões de comportamento distintos e padrões disponíveis podem mudar com o estado. Propriedades e notificações representam partes da capacidade.
Aplicação proposta: Descobrir capacidade permitida no mock antes de sugerir ação; verificar mudança prevista por pós-condição observável, não por evento recebido presumido como sucesso.
Teste independente proposto (não executado): Mock de formulário fictício: botão desabilitado, padrão removido após refresh, resposta atrasada e evento sem alteração. Não repetir ação se estado final incerto; recibo com resultado observado.

## W3C APG — Developing a Keyboard Interface
Fonte primária: https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/
Origem: W3C WAI ARIA Authoring Practices Guide; acesso: página oficial consultada 31/12/2026.
Direitos: consulta do guia; não copiar padrões de código, assets ou trechos.
Observação relatada: O guia distingue foco de item selecionado, deslocamento entre componentes e dentro de widgets, e gestão explícita da sequência de foco em componentes customizados.
Aplicação proposta: No simulador de interface próprio, modelar separadamente foco, seleção, visibilidade, capacidade e estado; navegação acessível é requisito de interface, não permissão para executar ações.
Teste independente proposto (não executado): Fixture de lista, popup e toolbar fictícios: foco não altera seleção, fechar diálogo devolve foco, ação indisponível preserva documento, nenhum atalho global.

## W3C WebDriver Recommendation 2018
Fonte primária: https://www.w3.org/TR/webdriver1/
Origem: W3C Recommendation 05/06/2018, contrato de teste de navegador; acesso: página oficial consultada 31/12/2026.
Direitos: W3C permissive document license; síntese sem copiar implementação, sem executar em serviço externo.
Observação relatada: Uma referência a elemento pertence a um contexto de documento; elemento desconectado ou fora do documento ativo perde validade. Interação é condicionada à disponibilidade do alvo.
Aplicação proposta: Simular referências versionadas num HTML local fictício, com validação de atualidade de estado e janela. Usar somente prova de estado mock; sem navegador real, sessão de usuário, credenciais ou bypass.
Teste independente proposto (não executado): Mock de elemento removido e recriado com mesmo texto, troca de contexto, alvo coberto e timeout. Rejeitar referência vencida, não usar clique por coordenada como alternativa.
