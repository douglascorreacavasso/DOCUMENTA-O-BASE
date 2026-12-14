# Protocolo universal de engenharia, desenvolvimento e continuidade

**Idealização e direção: Douglas Corrêa Cavasso. Consolidação de 14/12/2026.**

Aplicável a projetos existentes e futuros, inclusive ao Triângulo. Base: adendo de 08/12/2026, seção CONTINUIDADE, e Revisão 4 (instalação e código) do documento mestre. É uma norma de trabalho e critérios de aceitação, não uma declaração de que todos os programas já os cumprem. Fichas específicas e pesquisas permanecem no documento mestre.

## 0. Regra Zero — o documento não é o estado real do software

- O pedido explícito mais recente do autor, decisões autorizadas e contratos vigentes orientam a intenção. Código identificado por hash, execução, testes reproduzidos e feedback datado sustentam a evidência. Descrições antigas, mockups e relatórios são históricos, não autorização para reconstruir.
- Antes de alterar: localizar repositório e versão ativos; ler AGENTS.md quando existente; verificar mudanças não salvas, fila, travas, funções, telas, dados, integrações, testes e histórico. Registrar divergências.
- Classificar requisitos em confirmado em execução, presente sem teste, parcial demonstrado, ausente demonstrado, solução equivalente, conflito ou não verificado. Ausência documental não prova ausência no código.
- Programa finalizado recebe manutenção incremental. Preservar comportamento, interfaces, dados, desempenho, formatos e funções aprovados. Não substituir motores ou instalar dependências sem necessidade.
- Não tocar no cérebro canônico, mover pastas, sobrescrever trabalho, publicar ou aplicar mudanças reais sem a autorização exigida. Experimentar em cópias isoladas. Não compartilhar segredos, dados privados ou grafos automaticamente.
- Sem acesso ao código ou ambiente: marcar NÃO VERIFICADO. Não inventar testes, números, funcionalidades, capturas, agentes ou resultados.

## 1. Fundação universal: contratos e decomposição

Identidade estável: id, nome, objetivo, não objetivos, plataforma, versão observada, caminho ativo, entradas/saídas e esquemas, dependências, permissões, restrições, requisitos aprovados, critérios de conclusão e fonte datada. Separar requisito, proposta e implementação observada.

Hierarquia: **programa → módulo → motor → ferramenta → ação → micro-operação**. Vincular cada item a arquivos, dependências, testes e requisitos; não reutilizar identificadores para funções distintas.

Ficha mínima de micro-operação: ID, versão, gatilho, pré-condições, entrada (tipo, unidade, limites), passos determinísticos, saída, efeitos colaterais, invariantes, falhas, diagnóstico, tratamento, rollback, testes positivo/negativo/de limite, evidência e evento de grafo.

Receita = sequência de micro-operações com parâmetros, dependências e validação. Fórmula = expressão, variáveis, unidades, domínio, hipótese, tolerância, exemplo, caso extremo, referência e teste. Não inventar coeficientes ou precisão.

Ordenar tarefas pelo grafo de dependências; ciclos precisam de condição de parada. Cada tarefa tem entrada, entrega mínima, teste de aceitação e plano de reversão.

## 2. Motores compartilhados e transferência

Inventariar antes de criar bibliotecas: _COMUM, CELULAR, VOZ_PRONTA, TOUR_GUIADO, NERAEL_GEP e motores de geometria, física, visão e mídia. Confirmar APIs, versões, licenças e contratos. Preferir adaptadores a migrações invasivas; programas permanecem independentes.

Contratos por domínio:
- Geometria: coordenadas, unidades, transformações, malha, topologia, tolerâncias.
- Física: passo temporal, massa, rigidez, colisões, limites, estabilidade.
- Visão: imagem de origem, escala, regiões, confiança, correspondências e ambiguidades.
- Áudio: amostragem, canais, duração, direitos e proveniência.
- Padrões: partição treino/teste, hipótese, métrica, linha de base, incerteza e ausência de vazamento.
- Interface: tour, feedback, persistência, acessibilidade, perfil móvel e identidade de cada produto.

Mensagem mínima de integração: schema_version, event_id, producer_id, producer_version, timestamp, correlation_id, input_ref, payload, provenance, status, error_code. Rejeitar versões incompatíveis; idempotência quando possível; registrar timeout, cancelamento e erros sem dados sensíveis.

Transferência: origem → capacidade → contrato → adaptação → teste independente no destino → promoção autorizada. O sucesso num programa não comprova o mesmo no destino.

## 3. Pesquisa de implementação, mimetismo e engenharia reversa

Pesquisar apenas lacunas demonstradas. Registrar URL, data, licença, versão, trecho pertinente, aplicabilidade, alternativa e teste. Pesquisa é proposta até aprovação.

Receita de reconstrução:
1. Delimitar referência e autorização.
2. Capturar entradas, estados e saídas observáveis.
3. Decompor geometria, aparência, movimento e interação.
4. Inferir hipóteses com confiança e alternativas.
5. Construir modelo mínimo independente.
6. Comparar sob entradas idênticas.
7. Testar casos novos.
8. Gerar 5–10 variações válidas quando aplicável.
9. Registrar diferenças e limites.
10. Promover somente após aprovação.

Modos: clone por imagem, réplica comportamental e criação do zero, respeitando licenças e permissões. Não contornar controles de acesso. Se a referência não determina profundidade ou mecanismo, marcar hipótese.

Perspectivas pertinentes: visual, geométrica, matemática, física, temporal, funcional, lógica, comportamental, relacional, estrutural, estatística e cognitiva.

Por lacuna: pergunta → fonte existente → algoritmo candidato → fórmula/pseudocódigo → protótipo isolado → teste oculto → comparação com versão ativa → proposta de integração.

## 4. Especificação individual e interfaces

Ler seções cumulativas e registros posteriores, mas reconstruir inventário pelo software ativo. Vincular cada requisito ao teste correspondente. Não impor tecnologia nova por padrão.

Ficha de tela: ID, rota, função, elementos, estados vazio/carregamento/erro/sucesso, ação de cada controle, permissões, foco, atalhos, toque, cancelamento, desfazer/refazer, persistência e teste de navegação. Distinguir mockup de captura real.

Testar mouse, teclado, toque, pinça e orientação quando aplicáveis. Evitar sobreposição, rolagem presa, perda de foco e alvos pequenos. Medir desempenho, memória e FPS no dispositivo definido; não declarar metas atingidas sem medir.

Acesso móvel local, quando previsto: PIN aleatório por sessão, expiração, limitação de tentativas, proteção de dados e rotas administrativas. Vitrine pública, PWA e aplicativo local são perfis distintos. Preservar exceções aprovadas.

## 5. Bancadas, maturidade e melhoria incremental

Executar testes adequados ao requisito: unitários, propriedades, integração, ponta a ponta, limites, adversariais em ambiente autorizado e isolado, inéditos, regressão, desempenho e uso real. Preservar testes aprovados. Registrar sementes e casos únicos; não confundir número de ciclos com qualidade da cobertura. Separar treino de prova oculta.

Maturidade por funcionalidade: M0 ideia; M1 pesquisa; M2 especificação; M3 protótipo; M4 implementação; M5 testes básicos; M6 testes complexos; M7 integração; M8 uso real; M9 aprendizado validado quando aplicável; M10 superioridade demonstrada contra referência definida. Evidência desconhecida não equivale a rebaixamento.

Gate: baseline → teste que demonstra falha/oportunidade → alteração mínima em cópia → repetir baseline e teste novo → comparar métricas → revisar efeitos colaterais → aprovar ou reverter. Sem regressão crítica, contratos obrigatórios aprovados, ganho demonstrado; tolerâncias definidas antes de testar.

Registro: experiment_id, versão antes/depois, hipótese, dados, seed, ambiente, comando, esperado/observado, tempo, falhas, logs, evidências e decisão. Guardar também fracassos. Diferenciar teste simulado, teste de código, navegador, sistema nativo e hardware.

## 6. Documentação processável por IA

O Word é mestre de intenção, pesquisa e histórico; código ativo é evidência de implementação. Derivados são índices versionados, não fontes independentes de verdade. Gerar somente após inspeção e quando pertinente.

- AGENTS.md: regras, autorização e ordem de leitura.
- OBJETIVOS.md: identidade e requisitos com origem.
- ARQUITETURA.json, FUNCIONALIDADES.json, DEPENDENCIAS.json: módulos, contratos e relações.
- MICRO_OPERACOES.jsonl, FORMULAS.json, RECEITAS.json: operações, parâmetros e validação.
- TELAS.json, PESQUISA.md: ações, estados, fontes e hipóteses.
- TESTES.json, CONTRATO.py: casos e propriedades, sem substituir contratos vigentes.
- ESTADO_ATUAL.json, PROXIMA_TAREFA.json, HISTORICO.md: evidência datada, próxima ação, decisões e falhas.

Campos desconhecidos ficam nulos. Derivados registram source_ref, source_revision, code_revision, generated_at, schema_version e checksum. Resolver divergências antes de executar.

Contexto progressivo: L0 identidade; L1 estado/objetivo; L2 tarefa; L3 motor/dependências; L4 operações/receitas; L5 pesquisa; L6 histórico sob demanda. Carregar somente o necessário, incluindo restrições obrigatórias.

## 7. Triângulo, grafo e passagem de trabalho

SUPERVISOR reconcilia estado, tarefa autorizada, recursos, travas e checkpoint. VIGIA reproduz falhas e testa contratos em cópias. FORJA propõe alteração mínima e usa receitas conhecidas antes de modelos permitidos. Laboratório e Qualificador validam de forma independente; o autor da mudança não deve aprová-la sozinho.

Fila: id, programa, versão-base, requisito, escopo, prioridade, dependências, orçamento, timeout, estado, checkpoint, contrato, rollback e autorização. Estados: descoberta → triagem → proposta → bancada → avaliação → aguardando aprovação → aplicação autorizada → verificação → concluída/revertida. Não reabrir sem pedido ou evidência de regressão.

Grafo: nós de domínio, ações, receitas, hipóteses, evidências e falhas; arestas tipadas com peso, origem, versão e confiança. Distinguir dados sintéticos, observações, hipóteses, experiência e conhecimento confirmado. Aprendizado de infraestrutura externa não é aprendizado interno do Nerael. Não escrever no cérebro canônico sem contrato e autorização.

Ordem: receita comprovada → composição → busca no grafo → hipótese/simulação → professor externo permitido → validação independente → registro. Preservar histórico e impedir vazamento de provas ocultas.

Passagem entre IAs: versão/hash, estado antes/depois, arquivos/diffs, comandos, resultados, limitações, decisões protegidas, próxima tarefa, retomada, rollback e experiência. Retomar checkpoint válido e revalidar dependências, sem repetir etapas concluídas.

## 8. Padrão universal de instalação e atualização (Revisão 4)

Aplicar aos produtos desktop que precisem de instalação; preservar exceções de web/PWA, bibliotecas, forks, acervos e protótipos. Kit parametrizado com identidade própria, sem substituir um instalador existente que cumpra o contrato. Windows primeiro; Linux e macOS com builds e testes nativos.

Assistente gráfico personalizado: nome, logotipo, ícone, versão, autor, idioma, requisitos, espaço, licença, modo offline, navegação por teclado e DPI. Aplicativo em janela própria quando previsto. Não usar BAT como aplicativo final, nem abrir navegador por padrão.

| Detecção | Modo |
|---|---|
| Ausente | Instalar |
| Anterior | Atualizar |
| Igual | Reparar/desinstalar |
| Incompleta | Recuperar |
| Superior | Bloquear downgrade automático |

Detectar registro e manifesto, escopo, arquitetura, caminho e integridade; não executar binário encontrado apenas para descobrir versão. Comparar versões semanticamente, incluindo canal e pré-release. Se houver conflito, pedir escolha.

Destino, espaço, atalhos, componentes opcionais, dependências, permissões, rede e backup devem ser apresentados antes de aplicar. Exibir progresso medido por etapa; quando não mensurável, indicador indeterminado. Cancelamento seguro e logs consultáveis.

Manifesto: schema, product_id estável, version, commit, channel, os, arch, entrypoint, data_schema, min_data_schema, package_sha256, signature_ref, components, migration_plan, health_check. Preservar AppId existente. Hash e assinatura verificáveis em metadados externos. Dados e binários separados; segredos em cofre do sistema; preservar perfis, projetos, receitas, grafos e configurações.

Transação: obter trava → verificar pacote/assinatura/requisitos → pausa segura → backup verificável → preparar payload → migrar cópia → ativar → health check sem efeitos reais → registrar sucesso. Em falha, restaurar versão/dados, registrar diagnóstico e liberar trava. Diário persistente para recuperação de interrupções; não prometer atomicidade global. Desinstalação preserva dados por padrão.

Configurações > Atualizações: versão, canal, última verificação, disponibilidade, notas, tamanho, verificar, baixar e instalar mediante confirmação; pacote offline validado; pausa segura e reinício decidido pelo usuário. Sem execução arbitrária de scripts remotos.

Build: runtime escolhido conforme produto; versões fixadas, inventário/SBOM, licenças, binários por arquitetura em ambiente limpo, assinatura/notarização quando aplicável. Nunca desativar proteções do sistema. Windows: instalador assistido e launcher nativo; macOS: bundle .app e .pkg/.dmg; Linux: .deb/.rpm ou portátil identificado como tal.

Pipeline: lint/teste → build nativo → inventário/licenças → assinatura/hashes → instalação limpa/upgrade/rollback em VM → evidência → release. Separar nightly/beta/stable; não promover sem homologação. Página raiz: finalidade, sistemas, versão, notas, requisitos, download e checksum. Sugestão por SO com escolha manual. Vitrine não executa o backend local; jogos web aprovados permanecem acessíveis.

## 9. Portão de conclusão e publicação

Antes de começar: qual versão está ativa? O que já funciona? Qual falha ou oportunidade foi demonstrada? Qual pedido autoriza? Qual alteração mínima resolve? Como provar ausência de regressão?

Antes de concluir: registrar versão efetivamente entregue, mudanças, testes reproduzíveis, falhas, limitações, evidência, próxima ação e rollback. Preservar resultados anteriores. Publicação exige autorização; confirmar commit/release depois da operação, não antes.

A documentação central fica em DOCUMENTA-O-BASE: um Word mestre cumulativo e este protocolo. Subdocumentos históricos já incorporados não precisam ser duplicados. Revisar privacidade, dados pessoais, credenciais e direitos das capturas antes de tornar o mestre público. Para arquivos grandes, utilizar Release ou Git LFS e confirmar hash e tamanho. Não alterar o código dos projetos para simplesmente atualizar a documentação.
