# 61 — MOTRIZ · Fábrica de Motores

Ficha técnica nº 61 · desenho V1 · 21/12/2026 · Idealização e direção: Douglas Corrêa Cavasso. Substitui o item "Ateliê de Motores — fábrica generalizada de motores" do inventário v2 (feedback de 19/12). Estado: desenho completo, sem código. As telas deste documento são mockups propostos com dados ilustrativos, não capturas de programa existente.

![Ícone oficial proposto — MOTRIZ (arquivo: imagens-dos-programas/61 - MOTRIZ - Fábrica de Motores/D61-I00)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores.png)

*Ícone oficial proposto — MOTRIZ (arquivo: imagens-dos-programas/61 - MOTRIZ - Fábrica de Motores/D61-I00)*

## 1. Por que este programa precisa existir

Entre 14 e 17/12/2026 o portfólio ganhou uma série de motores: ÍRIS, CINÉTICA, GÊNESIS, HEUREKA, DÉDALO, MORFOGÊNESE, ONÍRIA, PRÁXIS, MNEMOS, ATLAS, HEFESTO, MATERIA, MERCÚRIO, ÂNIMA, PERSUAS, MIMESIS, ÁGORA, TÊMIS e CERBERUS. Nenhum deles é um programa de tela para o usuário final: cada um é uma peça que outros programas consomem. Hoje cada motor carrega o seu próprio Studio, a sua própria forma de testar e o seu próprio jeito de guardar versões, o que gera dezenove maneiras diferentes de fazer a mesma manutenção.

A ausência ficou clara: falta o lugar onde os motores são construídos, consertados, provados, treinados, versionados e entregues. O MOTRIZ é esse lugar — uma fábrica única. Em vez de uma tela para cada motor, todos rodam e evoluem dentro dela.

## 2. Identidade

| Item | Definição |
|---|---|
| Nome | MOTRIZ — Fábrica de Motores (força motriz: o que põe os programas em movimento) |
| Slogan | Motor bom é motor provado. |
| Nº no portfólio | 61 (era "Ateliê de Motores") |
| Repositório pretendido | MOTRIZ-Fabrica-de-Motores (ainda não criado) |
| Ícone | Engrenagem de 12 dentes em traço branco envolvendo um núcleo hexagonal dourado com um raio (a energia do motor) e três conectores com pinos — o motor é uma peça plugável. Fundo em degradê de brasa: laranja #FF8A3D → telha #C2410C → grafite #1C1917, anel pontilhado e duas faíscas. |
| Paleta | fundo #100D0B · painéis #15110E/#1B1512 · bordas #33271F · brasa #FF8A3D · âmbar #FCD34D · texto #F3ECE4 · secundário #B89C86 · aprovado #6EE7B7 · alerta #FCD34D · falha #FB7185 |
| Clima visual | oficina/forja escura e quente; cartões de vidro fosco; nada de grafo de nós como tela principal (regra do padrão visual V1.3) |
| Grade | 1440×900, barra superior 56 px, menu lateral 214 px, inspetor à direita 300 px, rodapé de status 30 px |
| Plataforma | aplicativo de computador, Windows x64 como alvo, local e offline; Studio em HTML/CSS/JS servido em loopback (mesmo padrão dos motores) com núcleo Python |

## 3. O que a fábrica faz (as 11 funções)

| Função | O que significa na prática | Tela |
|---|---|---|
| Manutenção | abrir um motor, ver contrato, parâmetros, dependências, peças e diário; editar gera versão candidata | Bancada |
| Testar | rodar as provas do PTSA pelo CERBERUS e comparar candidata × ativa; bloqueia promoção com prova vermelha | Banco de Provas |
| Treinar | escolher dados, meta e limites; curva treino × validação; pausar, parar, ponto de retorno; MNEMOS guarda o aprendizado | Treino |
| Construir do zero | assistente em 5 passos: propósito → contrato → peças → provas iniciais → registrar; moldes prontos | Prancheta |
| Clonar | cópia independente para especializar, com genealogia e opção de herdar correções | Clonar |
| Extrair de programas | varrer o código de um programa, achar módulos que já são motores e transformar em motores independentes, com prova de equivalência | Extrator |
| Alternar | escolher qual versão cada programa usa, teste A/B e volta em um clique | Versões e Alternância |
| Melhorar | propostas automáticas (GÊNESIS evolui, ATLAS otimiza), cada uma provada; só fica o que ganhou em dados nunca vistos | Melhoria |
| Fundir | juntar a ideia de dois motores num novo: casa contratos, aponta conflitos, exige passar nas provas dos dois pais | Fusão |
| Criar a lista de motores | todos os motores da lista atual nascem ou são migrados para dentro do registro da fábrica | Galpão |
| Conectar e exportar | mapa de quem usa cada motor, impacto de mudanças e exportação em pacote .motor / SDK / HTTP local | Conexões |

## 4. Motores que a fábrica recebe

| Motor | Faz | Versão local (17/12) | Quem usa (principais) |
|---|---|---|---|
| ÍRIS | segmentação e atenção visual | 0.4.0 | OTA, OCROTA, VOTRA |
| CINÉTICA | movimento e física | 0.5.0 | PLAYER, ROBOFICINA, Studio Games |
| GÊNESIS | evolução criativa | 0.5.0 | CAIN, BIM, XODÓ, NERAEL, PLAYER |
| HEUREKA | descoberta científica | 0.7.0-alpha.1 | MRC, NERAEL |
| MERE / DÉDALO | engenharia robótica evolutiva | 0.6.0 | ROBOFICINA, XODÓ, Mesa3D, CAIN |
| MORFOGÊNESE | vida artificial | 0.5.0 | XODÓ, PLAYER |
| ONÍRIA | imaginação preditiva | V0.7 (local) | NERAEL, CAIN |
| PRÁXIS | manipulação e aprendizado motor | 0.4.0 | ROBOFICINA, VOTRA, CAIN |
| MNEMOS | aprendizado contínuo | 0.1.0 | todos (memória) |
| ATLAS | otimização universal | 0.4.0 | Mesa3D, Bolsa, VA |
| HEFESTO | engenharia generativa | 0.6 alpha | Mesa3D, ROBOFICINA, SCAN3D, ORIGAMI |
| MATERIA | física dos materiais | 0.4 | Mesa3D, ROBOFICINA, ORIGAMI |
| MERCÚRIO | inteligência comercial | 0.4.0 | Marketron, VA, Pesquisador, CMP |
| ÂNIMA | comportamento e animação | 0.4.0 | PLAYER, Studio Games, XODÓ |
| PERSUAS | eficiência comercial | 0.4.0 | Marketron, VA |
| MIMESIS | reconstrução visual e geométrica | 0.6.0-alpha | PLAYER, ORIGAMI, Mesa3D, HEFESTO |
| ÁGORA | mercados artificiais | 0.4.0-alpha | Bolsa, PREGÃO |
| TÊMIS | avaliação de riscos | 0.5.0 | Bolsa, PREGÃO, VA |
| CERBERUS | validação universal | 0.5.0 | a própria fábrica (provas) e todos |
| A extrair | Bolsa (Atalaia, Lente, Provador, Sentinela) · ARGOS (20 motores) · NERAEL (grafo de aprendizado) · MRC (motor de padrões) | — | — |

Versões conforme as fichas de 17/12/2026 no repositório DOCUMENTA-O-BASE. Nenhum desses motores tem release homologado; a fábrica parte desse estado, sem declarar nada como pronto.

## 5. Contrato padrão de motor (o que permite plugar todos)

Todo motor dentro do MOTRIZ é descrito por um arquivo motor.json e uma pasta de provas. Sem contrato, não entra no registro.

```
motor.json
  nome, versao, categoria, icone, slogan
  entradas[]    nome, tipo, unidade, faixa, obrigatório
  saidas[]      nome, tipo, unidade
  parametros[]  nome, padrão, faixa, efeito esperado
  capacidades[] (ex.: segmentar, simular, otimizar)
  dependencias[] com versão e licença
  limites       tempo, memória, GPU, rede (padrão: sem rede)
  provas/       perfil PTSA + sementes fixas
  origem        próprio | extraído | clonado | fundido  (+ pais)
  licenca       e notas de terceiros
```

## 6. Arquitetura

![Fluxograma — caminho de um motor dentro da fábrica](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I12%20-%20DIAGRAMA%20-%20Fluxograma%20da%20f%C3%A1brica.png)

*Fluxograma — caminho de um motor dentro da fábrica*

- Studio (HTML/CSS/JS) servido em 127.0.0.1, sem acesso externo por padrão.
- Núcleo Python 3.12: registro, orquestrador de trabalhos, verificador de contratos.
- Cada motor roda em processo isolado (worker) com limites de tempo e memória; uma falha não derruba a fábrica.
- Registro em SQLite (WAL): motores, versões, genealogia, sessões de treino, provas, alternâncias e pontos de retorno; tudo com hash SHA-256.
- Provas executadas pelo CERBERUS seguindo o PTSA v1.0; memória de treino e de tentativas no MNEMOS; evolução pelo GÊNESIS e otimização pelo ATLAS — a fábrica usa os próprios motores.
- Dados do usuário separados do programa (padrão do Protocolo Universal), backup automático antes de qualquer troca, instalador único com atualização e rollback.

## 7. Telas (11) — detalhe de cada uma

### 7.1 Galpão (início)

![Mockup proposto — tela_01_galpao.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I01%20-%20MOCKUP%20-%20tela_01_galpao%20-%20Galp%C3%A3o%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_01_galpao.png (1440×900, dados ilustrativos)*

Catálogo de todos os motores em cartões: ícone, versão, categoria, saúde (saudável / treinando / falhando) e quantos programas usam. Filtros por categoria, estado e ordenação. Painel direito com saúde geral, fila de trabalhos e avisos.

Ações: Novo motor do zero · Extrair · Clonar · Fundir · arrastar um cartão sobre outro abre a Fusão · clicar abre a Bancada

### 7.2 Bancada (manutenção)

![Mockup proposto — tela_02_bancada.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I02%20-%20MOCKUP%20-%20tela_02_bancada%20-%20Bancada%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_02_bancada.png (1440×900, dados ilustrativos)*

Ficha completa de um motor: contrato de entrada e saída, parâmetros com faixa, dependências, as peças internas com o estado de cada uma e o diário de mudanças.

Ações: Salvar como versão candidata · Rodar provas · Ver código · Exportar contrato

### 7.3 Banco de Provas (testar)

![Mockup proposto — tela_03_provas.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I03%20-%20MOCKUP%20-%20tela_03_provas%20-%20Banco%20de%20Provas%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_03_provas.png (1440×900, dados ilustrativos)*

Tabela de provas (contrato, reprodutibilidade, dados inválidos, regressão, desempenho, estresse), gráfico candidata × ativa, lista de falhas reproduzíveis com semente, e os portões para ativar.

Ações: Rodar tudo · Rodar só as falhas · Mandar para Melhoria · Exportar relatório HTML/JSON

### 7.4 Treino

![Mockup proposto — tela_04_treino.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I04%20-%20MOCKUP%20-%20tela_04_treino%20-%20Treino%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_04_treino.png (1440×900, dados ilustrativos)*

Curva de acerto em treino e em validação (dados nunca vistos), receita do treino (dados, divisão, meta, limites, semente), dados disponíveis e sessões anteriores. Alerta automático de “decorando, não aprendendo”.

Ações: Pausar · Parar e guardar · Salvar ponto de retorno

### 7.5 Prancheta (construir do zero)

![Mockup proposto — tela_05_prancheta.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I05%20-%20MOCKUP%20-%20tela_05_prancheta%20-%20Prancheta%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_05_prancheta.png (1440×900, dados ilustrativos)*

Assistente em 5 passos. No passo Contrato: tabelas de entradas e saídas e oito moldes (vazio, analisador de séries, percepção, simulador, otimizador, gerador evolutivo, classificador, memória). Checagem automática avisa quando o motor novo é parecido com um existente e sugere fundir.

Ações: Voltar · Próximo · Gerar esqueleto de código

### 7.6 Extrator (tirar motores de programas)

![Mockup proposto — tela_06_extrator.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I06%20-%20MOCKUP%20-%20tela_06_extrator%20-%20Extrator%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_06_extrator.png (1440×900, dados ilustrativos)*

Varre uma cópia do programa, lista os módulos candidatos com acoplamento e prontidão, sugere o contrato de cada um e explica o que precisa ser desacoplado. Exemplo: os 5 módulos da Bolsa de Valores.

Ações: Extrair os selecionados · Ver código · Só registrar

### 7.7 Clonar

![Mockup proposto — tela_07_clonar.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I07%20-%20MOCKUP%20-%20tela_07_clonar%20-%20Clonar%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_07_clonar.png (1440×900, dados ilustrativos)*

Escolhe a origem, o que levar (código, parâmetros, provas, dados, memória), nome e foco do clone e a regra de herança de correções. Mostra a árvore genealógica.

Ações: Criar clone · Comparar com o original

### 7.8 Fusão (dois motores em um)

![Mockup proposto — tela_08_fusao.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I08%20-%20MOCKUP%20-%20tela_08_fusao%20-%20Fus%C3%A3o%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_08_fusao.png (1440×900, dados ilustrativos)*

Os dois pais lado a lado com seus contratos, a tabela de casamento campo a campo (unificado, novo, herdado, conflito), compatibilidade em % e o nome provisório do fundido.

Ações: Gerar motor fundido (candidato) · Resolver conflito · Ver prévia do código

### 7.9 Versões e Alternância

![Mockup proposto — tela_09_versoes.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I09%20-%20MOCKUP%20-%20tela_09_versoes%20-%20Vers%C3%B5es%20e%20Altern%C3%A2ncia%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_09_versoes.png (1440×900, dados ilustrativos)*

Linha do tempo de versões, tabela de quais programas usam qual versão com troca individual e teste A/B, comparação lado a lado de duas versões e pontos de retorno.

Ações: Aplicar alternância · Voltar tudo para a anterior · Promover candidata a ativa

### 7.10 Melhoria

![Mockup proposto — tela_10_melhoria.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I10%20-%20MOCKUP%20-%20tela_10_melhoria%20-%20Melhoria%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_10_melhoria.png (1440×900, dados ilustrativos)*

Propostas de melhoria vindas das falhas, cada uma com o método (GÊNESIS, ATLAS, regra nova, treino) e o ganho medido em dados nunca vistos; ideias para pesquisar; regra de ouro.

Ações: Aplicar as aprovadas (gera nova candidata) · Rodar mais propostas

### 7.11 Conexões e exportação

![Mockup proposto — tela_11_conexoes.png (1440×900, dados ilustrativos)](imagens-dos-programas/61%20-%20MOTRIZ%20-%20F%C3%A1brica%20de%20Motores/D61-I11%20-%20MOCKUP%20-%20tela_11_conexoes%20-%20Conex%C3%B5es%20mockup%20proposto%2021-12-2026.png)

*Mockup proposto — tela_11_conexoes.png (1440×900, dados ilustrativos)*

Mapa programa → motores, impacto de mudar um motor, formatos de exportação (.motor, biblioteca Python, serviço HTTP local) e o contrato padrão.

Ações: Exportar pacote · Ver impacto

## 8. Caminho entre as telas

- Galpão → clique no cartão → Bancada → Rodar provas → Banco de Provas.
- Banco de Provas com falha → Melhoria → nova candidata → Banco de Provas.
- Banco de Provas tudo verde → Versões e Alternância → programas passam a usar a nova versão.
- Galpão → Novo motor → Prancheta (5 passos) → Banco de Provas (provas iniciais) → registro.
- Galpão → Extrair → Extrator → motores 0.1.0 no registro → Bancada.
- Arrastar um cartão sobre outro no Galpão → Fusão → candidata → Banco de Provas dos dois pais.
- Qualquer tela → Conexões mostra quem será afetado antes de alternar.

## 9. Regras que a fábrica não quebra

- O programa original nunca é alterado pela extração; trabalha-se numa cópia.
- Nenhuma versão vira ativa com prova vermelha; o botão fica bloqueado e diz o motivo.
- Melhoria só conta se ganhar em dados que o motor nunca viu e não piorar nenhum programa consumidor.
- Toda alternância cria ponto de retorno; voltar não apaga dados.
- Fusão e clone preservam os pais e registram a genealogia.
- Licença de terceiros é registrada e mantida; trecho sem licença clara não é extraído.
- Resultado desconhecido é mostrado como desconhecido — nunca como aprovado.
- Sem rede por padrão; nada é publicado ou enviado sem pedido.
- Modo Aula disponível em todas as telas; tutorial só na primeira execução.

## 10. Plano de construção

| Fase | Entrega | Prova de pronto |
|---|---|---|
| V0.1 | registro SQLite + contrato motor.json + Galpão + Bancada (leitura) | os 19 motores aparecem com versão e ícone |
| V0.2 | Banco de Provas ligado ao CERBERUS + portões | rodar e reprovar uma candidata de verdade |
| V0.3 | Versões e Alternância com ponto de retorno | trocar a versão usada por um programa e voltar |
| V0.4 | Prancheta com moldes + Clonar | criar um motor do zero e um clone, ambos aprovados nas provas iniciais |
| V0.5 | Treino com MNEMOS + alerta de sobreajuste | uma sessão de treino que vira candidata |
| V0.6 | Extrator (começando pela Bolsa) | 4 motores extraídos com prova de equivalência |
| V0.7 | Fusão (começando por MRC ⊕ MRCF) | fundido aprovado nas provas dos dois pais |
| V0.8 | Melhoria com GÊNESIS e ATLAS | ao menos uma melhoria real aplicada |
| V0.9 | Conexões + exportação .motor | pacote importado por um programa consumidor |
| V1.0 | instalador Windows único, atualização, rollback, homologação PTSA | instalação limpa aprovada em máquina real |

## 11. Riscos e limites honestos

- Os motores estão em estados muito diferentes (alguns só têm ficha e pacote local, sem repositório publicado). A V0.1 precisa começar pelo inventário real de cada um.
- Extrair motor de código acoplado nem sempre é possível sem reescrever; o Extrator mede a prontidão e pode dizer “não vale extrair”.
- Fundir dois motores pode gerar um motor pior que os pais; por isso a exigência de passar nas provas dos dois.
- Treinar exige dados; motores sem dados próprios ficam só com Bancada e Provas até haver base.
- A fábrica depende do CERBERUS para provar — se o CERBERUS falhar, a promoção para; isso é intencional.

## 12. Ideias para depois (avaliação de melhoria)

- Loja interna de motores: importar um .motor de outro computador com verificação de assinatura.
- “Motor do dia”: a fábrica roda as provas de um motor por noite e mostra a saúde de manhã.
- Relatório de dívida técnica por motor (dependências velhas, provas faltando, sem dono).
- Gerar automaticamente a ficha do motor no DOCUMENTA-O-BASE a partir do motor.json.
- Integração com o Arquiteto Infinity para pedir a uma equipe de IAs a correção de uma falha específica, com a prova já pronta.
- Modo comparação de motores de terceiros (ex.: MuJoCo × CINÉTICA) usando o mesmo contrato.

## 13. Implementação V0.1.0 — 21/12/2026

**Repositório:** [MOTRIZ-Fabrica-de-Motores](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores) · commit `29c9086`. Pasta local: `Documents\GitHub\MOTRIZ-Fabrica-de-Motores` · abrir com `ABRIR-MOTRIZ.bat`.

- **14 telas funcionando** (as 11 do desenho + **Modo Automático**, **Grafo de conhecimento** e Configurações). Núcleo Python só com biblioteca padrão, Studio HTML/CSS/JS em 127.0.0.1, SQLite local.
- **Modo Automático:** descrição em texto e/ou fluxograma desenhado → código (`motor.py`), contrato (`motor.json`), exemplos de regressão, nome, descrição do objetivo, **ícone e paleta** escolhidos pelo grafo de design (significado da cor, símbolo do conceito, contraste ≥ 4,5:1, matiz afastado dos motores existentes) e provas automáticas.
- **Grafo de conhecimento** que cresce: cada criação liga palavras → conceito; cada ícone reforça cor ↔ conceito; cada prova/treino vira evento; cada extração liga programa → motor → conceito.
- **Treino** de um motor específico (evolução 1+λ, divisão 70/15/15, alerta de sobreajuste) e **Melhoria** de qualquer motor treinável (3 estratégias, só aplica ganho medido no teste).
- **Extração real:** 76 pastas de `Documents\GitHub` varridas; **240 motores extraídos de 59 programas**; base exportada em `dados/base_aprendida.json` (263 motores, 1.470 nós e 2.237 ligações no grafo). As pastas dos motores de 17/12 (CINÉTICA, GÊNESIS, HEUREKA, ÍRIS, MERE, MORFOGÊNESE, ONÍRIA, PRÁXIS) só têm `STATUS.md`: o código deles não está nessas pastas, por isso entram como registro.
- **Testes:** 8 testes de unidade aprovados; teste de ponta a ponta das 14 telas no navegador sem erro de JavaScript; provas dos motores ECO, PRISMA, PULSO e LIMIAR aprovadas; treino do LIMIAR achou o limiar 0,395 (certo: 0,40) e subiu o acerto no teste de 77,8% para 100%, virando a versão ativa 0.1.1.
- **Limites:** contrato de motor extraído é inferido (revisar na Bancada); adaptador executável só para Python e gerado sob demanda; sem instalador ainda.

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 61

1. Verificar se algo já existente (CAIN, MNEMOS, RIP) serve de base antes de criar do zero. Por quê: evita mais um repositório duplicado
2. Definir o contrato padrão de motor (entrada, saída, parâmetros, métricas, testes). Por quê: é o que permite plugar todos
3. Criar repositório, tela, instalador e grafo. Por quê: programa novo

### Da análise da estrutura do código

1. **Alta.** Manter um motor só por função e marcar o que é cópia. Por quê: Parte da pasta motores/ é código copiado dos seus programas. Uma correção no original não chega à cópia.
2. **Média.** Guardar em cada motor de qual repositório e commit ele veio. Por quê: Permite avisar quando a cópia ficou velha.
3. **Média.** Pôr o grafo padrão no contrato dos motores. Por quê: É aqui que os motores 63 a 70 vão aprender, como você decidiu.


## Continuidade — 24/12/2026 (candidata)

[Revisão individual / índice desta rodada](atualizacoes/2026-12-24/rodada-candidatos/61-MOTRIZ.md) — **Candidatos histórico L7/federação; não repetir varredura**. Nesta branch candidata a documentação anterior permanece integral; evidências negativas, versões, pendências, origem e promoção estão explicitadas na revisão vinculada. Não substituir o histórico ou o documento Word original.


## 24/12/2026 — análise exploratória R1


**Origem:** extrator.py coincide byte a byte com git HEAD b7d5206a0f1d61c960220101b72b2efe4ba90fc2; cortes 12/60/20 e rank 2.5 preexistentes.

**Alteração:** AST/Padrões JS registram todos métodos e funções/classes; candidatos de rank baixo disponíveis em análise paginada; varredura estática por cursor retomável em lotes. Candidatos não executados, pesos/contratos não alterados.

**Limites e pendências:** Scanner estático JS é heurístico; cursor pressupõe raiz imutável entre páginas (ausência do cursor detectada; nova inserção anterior pode exigir reinício), rescan seguro. Limites de tempo/tamanho e exclusão de dados/mídias/symlinks ficam. Gates de extração real e banco de grafo operacional ficam; namespace exploratório ainda não ligado GUI.

**Documento correspondente:** 61 - MOTRIZ-Fabrica-de-Motores.md e .docx

**Provas:** 7/7; arquivos originais conferidos pelo SHA256 e intactos. Diagnóstico não é homologação operacional, nem autorização para aplicar alterações reais.

Ver código e provas em https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/tree/c39fe5f9b64721bbe8478d7a4340ededc7844488/documentos/candidatos/ANALISE-EXPLORATORIA-R1. A candidata não substitui instalação, banco ou branch principal. Observações, hipóteses, testes e confirmação ficam distintos; nenhuma promoção ou pesos operacionais alterados.


Proveniência desta anotação transversal consolidada sem sobrescrever a revisão anterior: [documentação candidata d9c74e7](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/d9c74e7f7b2dbf0122e21403119a0ee937f36591).
